import requests
from bs4 import BeautifulSoup

# import re

# res=requests.get("https://ganjoor.net/hazin/ghazal-hz/sh307")
# title = re.findall(r'<title>(.*)</title>',res.text)
# print(title)


res=requests.get("https://ganjoor.net/hazin/ghazal-hz/sh307")

soup=BeautifulSoup(res.content,"html.parser")
print(soup.head.title.text)

images = soup.select("img")
print(images)