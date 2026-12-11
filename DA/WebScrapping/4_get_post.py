"""
2. GET vs POST Methods
HTTP provides different methods to communicate with servers.

A. GET Method
GET is used to retrieve information from a server.


B. POST Method
POST is used to send data to a server.
"""

# import requests

# # get method 
# url = "https://books.toscrape.com/"

# response = requests.get(url)

# print(response.status_code)
# print(response.text)


# post method 

import requests

url = "https://httpbin.org/post"
data = {
    "username": "student",
    "password": "12345"
}

response = requests.post(url, data=data)
print(response.status_code)
print(response.json())