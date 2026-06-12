import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime

FILENAME = "products.json"


class Product:

    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.history = []

    def check_price(self):
        response = requests.get(self.url)
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")
        price_text = soup.find("p", class_="price_color").text
        price = float(price_text.replace("£", ""))
        today = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.history.append({"date": today, "price": price})
        return price

    def latest_price(self):
        if len(self.history) == 0:
            return None
        return self.history[-1]["price"]

    def to_dict(self):
        return {"name": self.name, "url": self.url, "history": self.history}


def save_products(products):
    data = []
    for p in products:
        data.append(p.to_dict())
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=2)


def load_products():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        data = json.load(f)
    products = []
    for item in data:
        p = Product(item["name"], item["url"])
        p.history = item["history"]
        products.append(p)
    return products


products = load_products()

if len(products) == 0:
    products.append(Product("Sharp Objects", "https://books.toscrape.com/catalogue/sharp-objects_997/index.html"))

for p in products:
    price = p.check_price()
    print(f"{p.name}: £{price}")
    print(f"  History: {len(p.history)} entries")

save_products(products)
