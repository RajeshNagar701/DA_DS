
"""
What is Infinite Scroll?
Infinite scrolling is a website technique where new content automatically loads when users reach the bottom of the page.

Unlike traditional pagination, there may be no Next button or page number.

How Infinite Scroll Works:
1. User opens the website.
2. Initial content loads.
3. User scrolls down.
4. Website detects the scroll position.
5. JavaScript requests additional data.
6. New content appears.
7. Process repeats until no more content is available.

"""


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

# Open Chrome
driver = webdriver.Chrome()

# Store scraped records
all_quotes = {}

try:

    # Open infinite scroll website
    url = "https://quotes.toscrape.com/scroll"

    driver.get(url)

    wait = WebDriverWait(driver, 10)

    # Wait for initial quotes
    wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "quote")
        )
    )

    print("Website Loaded Successfully!")

    # Maximum scrolling attempts
    max_scrolls = 20

    for i in range(max_scrolls):

        # Find currently loaded quotes
        quotes = driver.find_elements(
            By.CLASS_NAME, "quote"
        )

        old_count = len(quotes)

        # Extract current quote data
        for quote in quotes:

            text = quote.find_element(
                By.CLASS_NAME, "text"
            ).text

            author = quote.find_element(
                By.CLASS_NAME, "author"
            ).text

            tags = quote.find_elements(
                By.CLASS_NAME, "tag"
            )

            tag_list = [
                tag.text for tag in tags
            ]

            # Avoid duplicate records
            all_quotes[text] = {
                "quote": text,
                "author": author,
                "tags": tag_list
            }

        print(
            f"Scroll {i + 1}: "
            f"{len(all_quotes)} unique quotes"
        )

        # Scroll to bottom
        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        # Wait for more quotes to load
        try:

            wait.until(
                lambda d: len(
                    d.find_elements(
                        By.CLASS_NAME, "quote"
                    )
                ) > old_count
            )

        except TimeoutException:

            print("No more quotes loaded.")
            break

    # Final output
    print("\nTOTAL QUOTES:", len(all_quotes))

    for item in all_quotes.values():

        print("\nQuote:", item["quote"])
        print("Author:", item["author"])
        print("Tags:", item["tags"])
        print("-" * 50)

finally:

    # Close browser
    driver.quit()
