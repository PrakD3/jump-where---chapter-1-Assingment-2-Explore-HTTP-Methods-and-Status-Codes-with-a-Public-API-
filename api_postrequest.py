import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "JumpWhere Assignment",
    "body": "Learning HTTP POST request",
    "userId": 1
}

response = requests.post(url, json=new_post)

print("Method:", "POST")
print("Status Code:", response.status_code)
print("Response:")
print(response.json())