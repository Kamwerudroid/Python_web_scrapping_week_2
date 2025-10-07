import requests
from bs4 import BeautifulSoup
import csv
import re


MOCK_RATE = 158.50  

response = requests.get("https://books.toscrape.com/")

# Check for successful response before continuing
if response.status_code != 200:
    print(f"Failed to fetch the page. Status code: {response.status_code}")
    exit()

soup = BeautifulSoup(response.content, 'html.parser')

data = []
books = soup.find_all('article', class_='product_pod')

for book in books:
    title = book.h3.a['title']
        
    price_tag = book.find('p', class_='price_color').text
    
    # Remove the currency symbol (£) and convert to float
    price_gbp_str = re.sub(r'[^\d.]', '', price_tag)
    try:
        price_gbp = float(price_gbp_str)
    except ValueError:
        print(f"Warning: Could not convert price for '{title}'. Skipping.")
        continue
    
    converted_price_kes = round(price_gbp * MOCK_RATE, 2)
    
    price_kes = f"KES {converted_price_kes:.2f}"
    
    availability = book.find('p', class_='instock availability').text.strip()
        
    data.append([title, price_kes, availability])

print(data)

file = open("books.csv", "w", newline='', encoding='utf-8')
writer = csv.writer(file)
writer.writerow(["Title", "Price (KES)", "Availability"]) 
writer.writerows(data)
file.close()

print("\nSuccessfully scraped, converted, and saved data to books.csv!")