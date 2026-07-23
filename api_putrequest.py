import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_post = {
    
    "id": 1,
    "title": "...",
    "body": "...",
    "userId": 1

}

response = requests.put(url, json=updated_post)

print("Method:", "PUT")
print("Status Code:", response.status_code)
print("Response:")
print(response.json())