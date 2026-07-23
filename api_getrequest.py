import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Method:", "GET")
print("Status Code:", response.status_code)
print("Response:")
print(response.json())