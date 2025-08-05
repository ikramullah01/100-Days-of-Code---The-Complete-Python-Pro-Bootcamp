from bs4 import BeautifulSoup
import requests

URL = "https://amzn.eu/d/cAw5ABA"

response = requests.get(url=URL)

soup = BeautifulSoup(response.text,"html.parser")

price = soup.find(name="span",class_="a-price-whole")
price_fraction = soup.find(name="span",class_="a-price-fraction")
total_price = f"{price.getText()}{price_fraction.getText()}"
print(total_price)