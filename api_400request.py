import requests

url = "https://httpbin.org/status/400"

response = requests.get(url)

print("Method:", "GET")
print("Status Code:", response.status_code)
print("Response:")
print(response.text)
