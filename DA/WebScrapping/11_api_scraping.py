"""
What is an API?
API stands for Application Programming Interface.

An API allows two different applications to communicate and exchange data.

For example:
- A weather application gets weather information from a weather API.
- A shopping website gets product information from a product API.
- A mobile application gets user details from a backend API.
Simple real-life example:

Imagine you visit a restaurant:
1. You (customer) place an order.
2. The waiter takes your order to the kitchen.
3. The kitchen prepares the food.
4. The waiter brings the food to you.
An API works similarly:
1. Client sends a request.
2. API receives the request.
3. Server processes the request.
4. API returns a response.

What is JSON?
JSON stands for JavaScript Object Notation.

JSON is a lightweight data format used to exchange information between applications.

It is commonly used in API responses.


Remember:
- json.loads() converts JSON text into Python data.
- json.dumps() converts Python data into JSON text.
- response.json() converts a JSON API response into Python data directly.

"""

# Extract Specific Information

# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)

# users = response.json()

# for user in users:
#     print("ID:", user["id"])
#     print("Name:", user["name"])
#     print("Email:", user["email"])
#     print("City:", user["address"]["city"])
#     print("----------------------")



# Convert API Data into a Pandas DataFrame

# import requests
# import pandas as pd

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)
# users = response.json()
# df = pd.DataFrame(users)

# print(df[["id", "name", "username", "email"]])

# Save API Data into CSV

# import requests
# import pandas as pd

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)
# response.raise_for_status()

# users = response.json()

# records = []

# for user in users:
#     records.append({
#         "ID": user["id"],
#         "Name": user["name"],
#         "Username": user["username"],
#         "Email": user["email"],
#         "City": user["address"]["city"],
#         "Company": user["company"]["name"]
#     })

# df = pd.DataFrame(records)

# df.to_csv("users_data.csv", index=False)

# print("Data successfully saved!")
# print(df)





# # Practical 2 – Extract Posts from API

# import requests
# import pandas as pd

# url = "https://jsonplaceholder.typicode.com/posts"

# response = requests.get(url)
# response.raise_for_status()

# posts = response.json()

# records = []

# for post in posts:
#     records.append({
#         "Post ID": post["id"],
#         "User ID": post["userId"],
#         "Title": post["title"],
#         "Body": post["body"]
#     })

# df = pd.DataFrame(records)

# print(df.head())

# df.to_csv("posts_data.csv", index=False)

# print("Posts data exported successfully!")