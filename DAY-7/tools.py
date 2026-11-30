import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

SHOP_NAME = "PreethPhool Flower Shop"

MENU = {
    "rose bouquet": 299,
    "red roses": 199,
    "white roses": 249,
    "sunflower bouquet": 399,
    "mixed flower bouquet": 499,
    "orchid bouquet": 599,
    "flower basket": 799,
    "birthday bouquet": 449,
    "anniversary bouquet": 699,
    "wedding garland": 999
}


def save_order(order: dict, path="data/orders.csv"):

    os.makedirs("data", exist_ok=True)

    is_new = (
        not os.path.exists(path)
        or os.path.getsize(path) == 0
    )

    with open(path, "a", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "name",
                "item",
                "qty",
                "date",
                "occasion",
                "total"
            ]
        )

        if is_new:
            writer.writeheader()

        writer.writerow(order)