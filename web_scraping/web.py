import pandas as pd
import requests
from bs4 import BeautifulSoup
product_name=[]
prices=[]
description=[]
review=[]
for i in range(1,8):
 url=("https://www.flipkart.com/search?sid=tyy%2C4io&otracker=CLP_F"
 "ilters&p%5B%5D=facets.price_range.from%3DMin&p%5B%5D=facets.price_range.to%3D20000&page="+str(i))
 r=requests.get(url)
 # print(r)
 soup=BeautifulSoup(r.text,"lxml")
 # print(soup)
 short_page=soup.find("div",class_="DOjaWF gdgoEp")

 names=short_page.find_all("div",class_="KzDlHZ")
 #  print(len(names))
 for i in names:
    names=i.text
    product_name.append(names)
 #  print(len(product_name))

 price=short_page.find_all("div",class_="Nx9bqj _4b5DiR")
 for i in price:
    price=i.text
    prices.append(price)
 #  print(len(prices))

 desc=short_page.find_all("ul",class_="G4BRas")
 #  print(len(desc))
 for i in desc:
    desc=i.text
    description.append(desc)
 #  print(len(description))

 revie=short_page.find_all("div",class_="XQDdHH")
 # print(len(revie))
 for i in revie:
    revie=i.text
    review.append(revie)
 #  print(len(review))

 df=pd.DataFrame({"product Name":product_name,"Prices":prices,"Description":description,"Reviews":review})
print(df)
df.to_csv("Final_Scrap_data.csv")


