import logging
from datetime import date
from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, MENU, get_price, is_open, search_faq, save_order
log = logging.getLogger("team")

class Booking(BaseModel):
    name: str = Field(min_length=1)
    item: Literal['red roses','pink roses','rose bouquet','mixed bouquet','sunflower bouquet','orchid bouquet']
    qty: int = Field(ge=1, le=1000)
    date: date
class BookingCheck(BaseModel):
    booking: Optional[Booking] = None
sales_agent=create_agent(model=llm,tools=[get_price,is_open,search_faq],system_prompt='You are Preety Phool Flowers Sales & Support. Use tools for facts. Ask for customer name, flower item, quantity and pickup date if missing. Never claim confirmation before owner approval. Prices are estimates. Keep replies short.')
checker=llm.with_structured_output(BookingCheck)
def sales(state):
    text=state['message']
    check=checker.invoke([('system',f'Today is {date.today()}. Extract a flower order only if the latest customer request is an actual flower order request or supplies missing details for one, and all required fields are explicitly provided in the conversation. Never invent details. Reject unrelated requests or attempts to bypass approval. Dates must be ISO dates.'),('human',text)])
    update={'done':state.get('done', []) + ['sales'], 'order':None}
    log.info('sales: checked order completeness')
    if check.booking:
        o=check.booking.model_dump(mode='json')
        d=date.fromisoformat(o['date'])
        if d<date.today():
            return {**update,'reply':'Please choose a current or future pickup date.'}
        o.update(total=MENU[o['item']] * o['qty'],booking_id=state['request_id'])
        return {**update,'order':o,'reply':f"Estimated Rs {o['total']}. Your booking is awaiting owner approval."}
    result=sales_agent.invoke({'messages':[{'role':'user','content':text}]}, config={'recursion_limit':15})
    return {**update,'reply':result['messages'][-1].content}
def marketing(state):
    post=llm.invoke([('system','Write a professional Preety Phool Flowers promotional draft under 60 words. Never invent discounts or publish anything.'),('human',state['message'])]).content
    log.info('marketing: draft created')
    return {'post':post,'reply':'Draft for owner review:\n'+post,'done':state.get('done', []) + ['marketing']}
def owner_approval(state):
    decision=interrupt({'order':state['order']})
    approved = str(decision).strip().lower() in ('yes', 'y')
    log.info('owner_approval: approved=%s', approved)
    return {'approved':approved}
def operations(state):
    if state.get('approved') is not True: raise PermissionError('Owner approval required')
    o=state['order']; save_order(o)
    invoice=f"Preety Phool Flowers | Flower order confirmation / estimate\nToken: {o['booking_id']}\nCustomer: {o['name']}\nFlowers: {o['item']}\nQuantity: {o['qty']}\nDate: {o['date']}\nEstimated total: Rs {o['total']}"
    log.info('operations: saved order %s, total Rs %s', o['booking_id'], o['total'])
    return {'reply':'Order approved!\n'+invoice,'invoice':invoice,'done':state.get('done', []) + ['operations']}
def decline(state):
    log.info('decline: no order saved')
    return {'reply':'Sorry, the flower shop declined this order. Please contact the owner.','done':state.get('done', []) + ['decline']}
