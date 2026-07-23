# Chapter 1 - Assignment 2
## Explore HTTP Methods and Status Codes with a Public API

### Objective
The objective of this assignment is to understand how different HTTP methods work by sending requests to a public REST API using Python. I used the `requests` library to perform GET, POST, PUT, and DELETE requests, and also explored common HTTP error status codes such as 404 and 400.

---

# 1. GET Request

### URL
```
https://jsonplaceholder.typicode.com/posts/1
```

### Method
GET

### Status Code
200 OK

### Description
The GET request retrieves an existing resource from the server. The server successfully returned the details of Post #1.

---

# 2. POST Request

### URL
```
https://jsonplaceholder.typicode.com/posts
```

### Method
POST

### Request Body
```json
{
    "title": "JumpWhere Assignment",
    "body": "Learning HTTP POST request",
    "userId": 1
}
```

### Status Code
201 Created

### Description
The POST request creates a new resource on the server. The response included a newly generated ID, indicating that the server successfully created a new post.

---

# 3. PUT Request

### URL
```
https://jsonplaceholder.typicode.com/posts/1
```

### Method
PUT

### Request Body
```json
{
    "id": 1,
    "title": "Updated Title",
    "body": "This post has been updated using PUT",
    "userId": 1
}
```

### Status Code
200 OK

### Description
The PUT request updates an existing resource. Instead of creating a new post, it modifies the resource with ID 1.

---

# 4. DELETE Request

### URL
```
https://jsonplaceholder.typicode.com/posts/1
```

### Method
DELETE

### Status Code
200 OK

### Description
The DELETE request removes the specified resource from the server. The response confirmed that the delete request was processed successfully.

---

# 5. 404 Not Found

### URL
```
https://jsonplaceholder.typicode.com/invalidendpoint
```

### Method
GET

### Status Code
404 Not Found

### Description
The server was reachable, but the requested endpoint did not exist. Therefore, the server returned a 404 Not Found status.

---

# 6. 400 Bad Request

### URL
```
https://httpbin.org/status/400
```

### Method
GET

### Status Code
400 Bad Request

### Description
This request intentionally generated a 400 Bad Request response to demonstrate how servers respond when a request is considered invalid.

---

# Idempotent HTTP Methods

An HTTP method is called **idempotent** if sending the same request multiple times produces the same final state on the server.

| Method | Idempotent | Reason |
|---------|------------|--------|
| GET | Yes | Only retrieves data and does not modify the server. |
| POST | No | Creates a new resource every time the request is sent. |
| PUT | Yes | Repeated requests update the same resource without creating new ones. |
| DELETE | Yes | After the resource is deleted, sending the same request again does not change the final state. |

---

# Conclusion

This assignment helped me understand the purpose of the major HTTP methods used in REST APIs and how different HTTP status codes indicate the result of a request. Using Python's `requests` library provided practical experience in communicating with web APIs and interpreting server responses.