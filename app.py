'''
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
print(response.text)

soup = BeautifulSoup(response.text, "html.parser")

#soup is used to find 
title = soup.find("h1")

print(title.text)
'''
from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/")

def home():
    url = "https://books.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")

    books = []
    all_books = soup.find_all("h3")

    for book in all_books:
        title = book.find("a")["title"]
        books.append(title)
    
    return  render_template("index.html", books = books)

if  __name__ == "__main__":
    app.run(debug = True)
