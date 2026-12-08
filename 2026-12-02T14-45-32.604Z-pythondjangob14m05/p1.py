# import json

# data = '{"id":1,"name":"Leanne Graham","username":"Bret","email":"Sincere@april.biz","address":{"street":"Kulas Light","suite":"Apt. 556","city":"Gwenborough","zipcode":"92998-3874","geo":{"lat":"-37.3159","lng":"81.1496"}},"phone":"1-770-736-8031 x56442","website":"hildegard.org","company":{"name":"Romaguera-Crona","catchPhrase":"Multi-layered client-server neural-net","bs":"harness real-time e-markets"}}'

# print(data)

# py_data = json.loads(data)

# print(py_data["address"]["city"])


# requests / niquests

# import json
# import requests

# # res = requests.get("https://www.google.com/")
# res = requests.get("https://jsonplaceholder.typicode.com/users/9999")
# print(res)
# print(res.status_code)
# print(res.text)

# if res.status_code == 200:
#     print("Yeapp! We got it! ✌️")

#     # py_data = json.loads(res.text)
#     py_data = res.json()

#     print(py_data)

#     print(py_data["name"])
# elif res.status_code == 404:
#     print("Nope! Not Found!")


# https://www.startech.com.bd/product/search?search=mouse

# import requests

# res = requests.get(
#     url="https://www.startech.com.bd/product/search",
#     params={"search": "mouse"},
# )

# # Web Scraping

# print(res.status_code)
# print(res.url)

# with open("test.html", "w", encoding="utf-8") as f:
#     f.write(res.text)


# res = requests.post(
#     "https://jsonplaceholder.typicode.com/users/1",
#     data={
#         "name": "Zayed",
#     },
# )
# print(res.status_code)
# print(res.url)
# print(res.status_code)
# print(res.json())
# print(res.status_code)
# data = res.json()
# print(data)
# print(data[0]["address"])


# import requests

# url = "https://jsonplaceholderr.typicode.com/posts/99999"

# try:
#     res = requests.get(url)
#     res.raise_for_status()
#     print(res.json())
# except requests.exceptions.HTTPError as e:
#     print(e)
#     print("Kichu hoise!")


# import requests
# import time

# while True:
#     res = requests.get("https://jsonplaceholder.typicode.com/posts")
#     print(res.status_code)
#     time.sleep(1)
