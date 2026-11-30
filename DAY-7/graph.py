import json
import re

from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


# Order validation
class Order(BaseModel):

    name: str = Field(min_length=1)
    item: str = Field(min_length=1)
    qty: int = Field(ge=1)
    date: str = Field(min_length=1)
    occasion: str = "General"


# Shared state
class FlowerState(TypedDict, total=False):

    message: str
    order: dict
    approved: bool
    reply: str


# Sales and Support Agent
def sales(state: FlowerState) -> dict:

    prompt = f"""
    You are the Sales and Support Agent
    of PreethPhool Flower Shop.

    Available products:
    {MENU}

    Extract the customer order.

    Return only JSON in this format:

    {{
        "name": "customer name",
        "item": "product name",
        "qty": 1,
        "date": "required date",
        "occasion": "General"
    }}

    Rules:
    - Use exact menu product names.
    - Convert plural product names when appropriate.
    - Do not substitute unavailable products.
    - Do not invent missing information.
    - Return null for missing required details.
    - Quantity must be a positive integer.
    - Accept only one product per order.
    - Do not provide extra explanation.

    Customer message:
    {state["message"]}
    """

    response = llm.invoke(prompt)

    content = response.content.strip()

    match = re.search(r"\{.*\}", content, re.DOTALL)

    if not match:
        raise ValueError("Invalid AI response")

    details = json.loads(match.group())

    if not details.get("occasion"):
        details["occasion"] = "General"

    if details.get("item"):
        details["item"] = details["item"].strip().lower()

    order = Order.model_validate(details)

    if order.item not in MENU:
        raise ValueError("Flower product is not available")

    total = MENU[order.item] * order.qty

    return {
        "order": {
            **order.model_dump(),
            "total": total
        }
    }


# Owner Approval
def owner_approval(state: FlowerState) -> dict:

    decision = interrupt({
        "question": "Approve this flower order?",
        "order": state["order"]
    })

    return {
        "approved": str(decision).strip().lower()
        in ("yes", "y")
    }


# Operations Agent
def operations(state: FlowerState) -> dict:

    order = state["order"]

    save_order(order)

    return {
        "reply": (
            f"Thank you, {order['name']}! "
            f"Your order for {order['qty']} x "
            f"{order['item']} is confirmed. "
            f"Required date: {order['date']}. "
            f"Occasion: {order['occasion']}. "
            f"Total amount: Rs {order['total']}. "
            f"Thank you for choosing PreethPhool!"
        )
    }


# Rejected Orders
def decline(state: FlowerState) -> dict:

    return {
        "reply": (
            "Sorry! Your order was rejected "
            "by the owner. Please contact PreethPhool."
        )
    }


# Conditional routing
def after_approval(state: FlowerState) -> str:

    if state["approved"]:
        return "operations"

    return "decline"


# Create LangGraph
builder = StateGraph(FlowerState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(
    checkpointer=InMemorySaver()
)