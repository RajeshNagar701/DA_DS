"""
Dynamic Website?
A dynamic website is a website where content can change or load after the initial HTML page is received.

Many modern websites use JavaScript to load data from servers without reloading the entire page.

Examples:
- Facebook and Instagram feeds.
- E-commerce product listings.
- Google Maps.
- Live search suggestions.
- Websites with infinite scrolling.

Why JavaScript Websites Don't Load Properly with Requests
The Requests library downloads the HTTP response from the server. It does not execute JavaScript like a browser.

Solution: Use Selenium when we need a real browser to execute JavaScript and interact with webpage elements.

Introduction to Selenium
Selenium is a browser automation tool that allows Python programs to control web browsers such as Chrome, Firefox and Edge.

It can:
- Open websites.
- Click buttons.
- Enter text into forms.
- Scroll webpages.
- Wait for elements to load.
- Extract text and attributes.
- Interact with JavaScript-based websites.

"""


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:

    # Open dynamic website
    url = "https://quotes.toscrape.com/js/"

    driver.get(url)

    print("Website Title:", driver.title)

    # Wait until quotes appear
    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "quote")
        )
    )

    print("\nWebsite Loaded Successfully!")

    # Find all quote containers
    quotes = driver.find_elements(
        By.CLASS_NAME,
        "quote"
    )

    print("Total Quotes:", len(quotes))

    print("\nQUOTE DETAILS\n")

    # Extract information
    for quote in quotes:

        # Extract quote text
        text = quote.find_element(
            By.CLASS_NAME,
            "text"
        ).text

        # Extract author
        author = quote.find_element(
            By.CLASS_NAME,
            "author"
        ).text

        # Extract tags
        tags = quote.find_elements(
            By.CLASS_NAME,
            "tag"
        )

        tag_list = [
            tag.text for tag in tags
        ]

        # Display information
        print("Quote:", text)
        print("Author:", author)
        print("Tags:", ", ".join(tag_list))

        print("-" * 50)

finally:

    # Close browser
    driver.quit()
