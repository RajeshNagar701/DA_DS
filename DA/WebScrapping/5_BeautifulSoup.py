"""
Introduction to BeautifulSoup
BeautifulSoup is a Python library used to parse HTML and XML documents.

It helps us extract specific information from websites without manually reading the entire HTML source code.

Example: Suppose a website contains 100 quotes. We want to extract:
- Quote text
- Author name
- Tags or categories

The find() method returns the first matching HTML element.
The find_all() method returns all matching HTML elements as a list.

"""
from bs4 import BeautifulSoup

# html = """
# <html>
# <body>
#     <h1>Python Web Scraping</h1>
#     <p>Welcome to Python.</p>
#     <p>Learning BeautifulSoup.</p>
# </body>
# </html>
# """

# soup = BeautifulSoup(html, "html.parser")
# heading = soup.find("h1")
# print(heading.text)   # Python Web Scraping



# Find using class:

# html = """
# <div class="product">
#     <h2>Laptop</h2>
#     <p class="price">50000</p>
# </div>
# """

# soup = BeautifulSoup(html, "html.parser")
# price = soup.find("p", class_="price")
# print(price.text)

# 3. Understanding find_all()
# The find_all() method returns all matching HTML elements as a list.

# html = """
# <html>
# <body>
#     <h2>Python</h2>
#     <h2>Java</h2>
#     <h2>PHP</h2>
# </body>
# </html>
# """

# soup = BeautifulSoup(html, "html.parser")
# headings = soup.find_all("h2")

# for heading in headings:
#     print(heading.text)

# output:    

# Python
# Java
# PHP


# CSS Selectors – select() and select_one()
# BeautifulSoup provides two important methods:
# - select() – Returns all matching elements.
# - select_one() – Returns the first matching element.


import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://quotes.toscrape.com/"

# Send HTTP request
response = requests.get(url, timeout=15)

# Check response
if response.status_code == 200:

    print("Website Connected Successfully!")

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all quote containers
    quotes = soup.find_all("div", class_="quote")

    print("\nTotal Quotes:", len(quotes))

    print("\nQUOTE DETAILS\n")

    # Extract quote information
    for quote in quotes:

        # Extract quote text
        text = quote.find(
            "span", class_="text"
        ).get_text(strip=True)

        # Extract author
        author = quote.find(
            "small", class_="author"
        ).get_text(strip=True)

        # Extract tags
        tags = quote.find_all("a", class_="tag")

        tag_list = [
            tag.get_text(strip=True)
            for tag in tags
        ]

        # Display information
        print("Quote:", text)
        print("Author:", author)
        print("Tags:", ", ".join(tag_list))
        print("-" * 60)

else:
    print("Website Error:", response.status_code)
