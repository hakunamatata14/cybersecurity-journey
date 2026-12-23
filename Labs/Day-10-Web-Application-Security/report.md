# Day 10: Web Application Security Fundamentals

**Date:** 23 December 2026

## Objective
Understand HTTP requests, HTTP responses, methods and status codes using Burp Suite and curl.

## Tools Used
- Kali Linux
- Burp Suite Community Edition
- curl
- Python HTTP Server

## Practical Tasks

### 1. GET Request
Command:
curl -v --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/

Result:
- Status: 200 OK
- Retrieved local webpage content.
- Identified request headers.

### 2. POST Request
Command:
curl -v --proxy http://127.0.0.1:8080 -d "username=vinayak&role=student" http://127.0.0.1:8000/

Result:
- Status: 501 Unsupported method.
- Observed POST request body and Content-Type.
- The Python server does not support POST by default.

### 3. 404 Response
Command:
curl -i --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/nonexistent

Result:
- Status: 404 File Not Found.
- Server returned an HTML error page.

### 4. HEAD Request
Command:
curl -I --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/

Result:
- Status: 200 OK.
- Retrieved response headers without the response body.

## HTTP Methods Learned
- GET: Retrieves resources.
- POST: Submits data.
- HEAD: Retrieves response headers only.

## HTTP Status Codes Learned
- 200: OK
- 201: Created
- 301: Moved Permanently
- 302: Found
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error
- 501: Not Implemented

## Key Learnings
- Understood HTTP request and response structures.
- Practised capturing HTTP traffic through Burp Suite.
- Analysed request headers and POST body.
- Compared GET, POST and HEAD methods.
- Identified common HTTP status codes.

## Conclusion
Successfully practised HTTP fundamentals using a local web server, curl and Burp Suite.# Day 10: Web Application Security Fundamentals

**Date:** 23 December 2026

## Objective
Understand HTTP requests, HTTP responses, methods and status codes using Burp Suite and curl.

## Tools Used
- Kali Linux
- Burp Suite Community Edition
- curl
- Python HTTP Server

## Practical Tasks

### 1. GET Request
Command:
curl -v --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/

Result:
- Status: 200 OK
- Retrieved local webpage content.
- Identified request headers.

### 2. POST Request
Command:
curl -v --proxy http://127.0.0.1:8080 -d "username=vinayak&role=student" http://127.0.0.1:8000/

Result:
- Status: 501 Unsupported method.
- Observed POST request body and Content-Type.
- The Python server does not support POST by default.

### 3. 404 Response
Command:
curl -i --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/nonexistent

Result:
- Status: 404 File Not Found.
- Server returned an HTML error page.

### 4. HEAD Request
Command:
curl -I --proxy http://127.0.0.1:8080 http://127.0.0.1:8000/

Result:
- Status: 200 OK.
- Retrieved response headers without the response body.

## HTTP Methods Learned
- GET: Retrieves resources.
- POST: Submits data.
- HEAD: Retrieves response headers only.

## HTTP Status Codes Learned
- 200: OK
- 201: Created
- 301: Moved Permanently
- 302: Found
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error
- 501: Not Implemented

## Key Learnings
- Understood HTTP request and response structures.
- Practised capturing HTTP traffic through Burp Suite.
- Analysed request headers and POST body.
- Compared GET, POST and HEAD methods.
- Identified common HTTP status codes.

## Conclusion
Successfully practised HTTP fundamentals using a local web server, curl and Burp Suite.
