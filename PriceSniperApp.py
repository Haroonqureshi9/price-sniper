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


def add_product():
    name = input("Product name: ")
    url = input("Product URL: ")
    products.append(Product(name, url))
    save_products(products)
    print(f"Now watching: {name}")


def check_all():
    if len(products) == 0:
        print("No products being watched yet.")
        return
    print("\n🔍 Checking prices...")
    for p in products:
        old_price = p.latest_price()
        new_price = p.check_price()
        if old_price is None:
            print(f"  {p.name}: £{new_price} (first check)")
        elif new_price < old_price:
            drop = (old_price - new_price) / old_price * 100
            print(f"  📉 {p.name}: £{new_price} — DOWN {drop:.1f}% from £{old_price}!")
        elif new_price > old_price:
            print(f"  📈 {p.name}: £{new_price} (up from £{old_price})")
        else:
            print(f"  {p.name}: £{new_price} (no change)")
    save_products(products)


def show_history():
    if len(products) == 0:
        print("No products being watched yet.")
        return
    for p in products:
        print(f"\n--- {p.name} ---")
        for entry in p.history:
            print(f"  {entry['date']}: £{entry['price']}")


def remove_product():
    if len(products) == 0:
        print("No products to remove.")
        return
    for index, p in enumerate(products):
        print(f"{index + 1}. {p.name}")
    number = int(input("Number to remove: "))
    if 1 <= number <= len(products):
        removed = products.pop(number - 1)
        save_products(products)
        print(f"Stopped watching: {removed.name}")
    else:
        print("Invalid number.")


products = load_products()

while True:
    print("\n--- PRICE SNIPER ---")
    print("1. Add product to watch")
    print("2. Check all prices now")
    print("3. Price history")
    print("4. Remove product")
    print("5. Quit")
    choice = input("Choose option 1-5: ")
    if choice == "1":
        add_product()
    elif choice == "2":
        check_all()
    elif choice == "3":
        show_history()
    elif choice == "4":
        remove_product()
    elif choice == "5":
        print("Happy sniping! 🎯")
        break
    else:
        print("Invalid choice, try again.")