import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/catalogue/page-1.html"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

titles, prices, availabilities = [], [], []
books = soup.find_all('article', class_='product_pod')

for book in books:
    titles.append(book.h3.a['title'])
    prices.append(book.find('p', class_='price_color').text)
    availabilities.append(book.find('p', class_='instock availability').text.strip())

df = pd.DataFrame({'Book Title': titles, 'Price': prices, 'Availability': availabilities})
df.to_csv('scraped_books_dataset.csv', index=False)

print("\n=========================================")
print("🎉 TASK 1 COMPLETE: Dataset Scraped Successfully!")
print("=========================================")
print(df.head())