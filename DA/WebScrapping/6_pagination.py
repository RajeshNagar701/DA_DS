"""
What is Pagination?
Pagination is the process of dividing website content into multiple pages instead of displaying all records on a single page.

For example, an e-commerce website may have 1000 products, but it displays only 20 products per page.

To view more products, users click:
- Next
- Previous
- Page 1, 2, 3, 4
- Last Page

"""



#Practical – Scrape Quotes from Multiple Pages

import requests
import time
from bs4 import BeautifulSoup

# Website base URL
base_url = "https://quotes.toscrape.com/page/{}/"

# Store all scraped records
all_quotes = []

# Loop through first 5 pages
for page in range(1, 6):

    url = base_url.format(page)

    print("\nScraping Page:", page)

    try:

        response = requests.get(url, timeout=15)

        # Check HTTP status
        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Find all quote containers
        quotes = soup.find_all(
            "div",
            class_="quote"
        )

        # Extract information
        for quote in quotes:

            text = quote.find(
                "span",
                class_="text"
            ).get_text(strip=True)

            author = quote.find(
                "small",
                class_="author"
            ).get_text(strip=True)

            tags = quote.find_all(
                "a",
                class_="tag"
            )

            tag_list = [
                tag.get_text(strip=True)
                for tag in tags
            ]

            # Store in dictionary
            quote_data = {
                "quote": text,
                "author": author,
                "tags": tag_list,
                "page": page
            }

            all_quotes.append(quote_data)

            print("Author:", author)
            print("Quote:", text)

        print("Page Completed:", page)

        # Wait before next request
        if page < 5:
            time.sleep(2)

    except requests.exceptions.RequestException as e:

        print("Error:", e)
        break

# Final result
print("\nTOTAL QUOTES SCRAPED:", len(all_quotes))

print("\nAll Quote Records:")
for item in all_quotes:
    print(item)
