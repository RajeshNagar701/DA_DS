"""
5. Practical – Fetch and Parse First Webpage

Website: https://books.toscrape.com/

"""
#Step 1: Create Python file


import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send HTTP request
response = requests.get(url, timeout=15)

# Check response
if response.status_code == 200:

    print("Website Connected Successfully!")

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Website title
    print("\nWebsite Title:")
    print(soup.title.get_text(strip=True))

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    print("\nBook Details:\n")

    for book in books:

        # Book name
        name = book.h3.a["title"]

        # Book price
        price = book.find(
            "p", class_="price_color"
        ).get_text(strip=True)

        # Book image
        image = book.img["src"]

        # Book link
        link = book.h3.a["href"]

        print("Book Name:", name)
        print("Price:", price)
        print("Image:", image)
        print("Link:", link)
        print("-" * 40)

else:
    print("Website Error:", response.status_code)
