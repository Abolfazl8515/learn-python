import requests
from bs4 import BeautifulSoup
import json


res=requests.get("https://www.entekhabcenter.com/product-category/product/audio-video/television")

soup=BeautifulSoup(res.content,"html.parser")

productsName = soup.select("a.stretched-link h3")
productsPrice = soup.select("div.text-end span.new-price")

products = []

for price,name in enumerate(productsName):
    products.append({"productName":name.text,"productPrice":productsPrice[price].text})

with open("scrapedInfo.json","w",encoding="utf-8") as infoFile:
    json.dump(products, infoFile, ensure_ascii=False, indent=4)


