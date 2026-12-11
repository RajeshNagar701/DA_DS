from bs4 import BeautifulSoup

html = """
<html>
<body>
    <h1>Python Web Scraping</h1>
    <p>Welcome to Python.</p>
    <p>Learning BeautifulSoup.</p>
</body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

print(soup.h1.text)
print(soup.p.text)