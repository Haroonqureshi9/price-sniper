import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/catalogue/sharp-objects_997/index.html"

response = requests.get(url)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

price = soup.find("p", class_="price_color").text

print(f"Current price: {price}")
