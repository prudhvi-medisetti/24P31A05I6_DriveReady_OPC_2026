import uuid

from langgraph.types import Command
from graph import graph
from tools import MENU, SHOP_NAME


print("=" * 55)
print("WELCOME TO", SHOP_NAME.upper())
print("AI Flower Order Management System")
print("=" * 55)

print("\nAVAILABLE FLOWERS AND BOUQUETS\n")

for item, price in MENU.items():
    print(f"{item.title():25} Rs {price}")

print("\nType 'quit' to exit.")


while True:

    msg = input("\nCustomer: ").strip()

    if msg.lower() == "quit":

        print("\nThank you for visiting PreethPhool!")
        break

    if not msg:
        continue

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        result = graph.invoke(
            {"message": msg},
            config
        )

        if result.get("__interrupt__"):

            order = result["__interrupt__"][0].value["order"]

            print("\n" + "=" * 45)
            print("OWNER APPROVAL REQUIRED")
            print("=" * 45)

            print("Customer :", order["name"])
            print("Product  :", order["item"])
            print("Quantity :", order["qty"])
            print("Date     :", order["date"])
            print("Occasion :", order["occasion"])
            print("Total    : Rs", order["total"])

            print("=" * 45)

            while True:

                answer = input(
                    "Approve order (yes/no): "
                ).strip().lower()

                if answer in ("yes", "no", "y", "n"):
                    break

                print("Please enter yes or no.")

            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBot:", result["reply"])

    except Exception as e:

        print("\nBot: Unable to process your order.")

        print(
            "Please provide your name, valid flower "
            "product, quantity and required date."
        )

        print("Error type:", type(e).__name__)
        print("Error details:", str(e))