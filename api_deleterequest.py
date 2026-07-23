import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url)

print("Method:", "DELETE")
print("Status Code:", response.status_code)
print("Response:")
print(response.text)