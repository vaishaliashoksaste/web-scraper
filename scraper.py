import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website for scraping practice
url = "https://books.toscrape.com/"

try:
    # Send request
    response = requests.get(url)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    # Find all book cards
    for book in soup.find_all("article", class_="product_pod"):

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        availability = book.find("p", class_="instock availability").text.strip()

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

    # Create DataFrame
    df = pd.DataFrame(books)

    # Display
    print(df)

    # Save CSV
    df.to_csv("books.csv", index=False)

    print("\nData saved to books.csv")

except requests.exceptions.RequestException as e:
    print("Error:", e) 