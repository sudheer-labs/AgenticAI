import json
import requests
from bs4 import BeautifulSoup

url = "https://www.axis.bank.in/cards/credit-card"

html = requests.get(url).text

soup = BeautifulSoup(html,"html.parser")

links=[]

for a in soup.find_all("a",href=True):
    href=a["href"]

    if "credit-card" in href:
        links.append(href)

print(set(links))