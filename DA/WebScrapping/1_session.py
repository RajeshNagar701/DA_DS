import requests

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=15)

# print("Status Code:", response.status_code)

# print("Website HTML:")
# print(response.text)