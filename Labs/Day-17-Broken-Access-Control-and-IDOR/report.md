# Day 17 – Broken Access Control and IDOR

## 1. Objective
Understand and test Broken Access Control and Insecure Direct Object References (IDOR) using OWASP Juice Shop.

## 2. Lab Environment
- OS: Kali Linux
- Application: OWASP Juice Shop
- Browser: Firefox
- Testing Tool: Burp Suite Community Edition
- Target: http://127.0.0.1:3000

## 3. Concepts Covered
- Authentication vs Authorization
- Broken Access Control
- IDOR (Insecure Direct Object Reference)
- Horizontal Privilege Escalation
- Resource Ownership Validation
- Burp Suite Repeater

## 4. Practical Testing

### Test 1: Access Own Basket
- Endpoint: GET /rest/basket/6
- HTTP Status: 200 OK
- Result: Own basket request succeeded.

### Test 2: Change Basket ID
- Endpoint: GET /rest/basket/7
- HTTP Status: 200 OK
- Response: data was null.
- Result: No basket data was returned.

### Test 3: Access Another Basket
- Endpoint: GET /rest/basket/1
- HTTP Status: 200 OK
- Authenticated User ID: 26
- Basket ID: 1
- Basket Owner User ID: 1
- Result: Basket data and product information were returned.

### Test 4: Repeatability
- Repeated GET /rest/basket/1.
- HTTP Status: 200 OK
- Result: The same basket data was returned again.

## 5. Security Finding

**Title:** Insecure Direct Object Reference (IDOR) in Basket API

**Affected Endpoint:**
GET /rest/basket/:id

**Severity:** Potentially High – requires impact assessment.

**Description:**
The authenticated user with ID 26 could retrieve basket information associated with User ID 1 by changing the basket identifier in the API request.

The server returned basket details and associated product information without an apparent ownership restriction.

**Impact:**
An authenticated attacker may be able to access other users' basket information, potentially exposing shopping activity and product selections.

**Evidence:**
- HTTP 200 response for basket ID 1.
- Response contained UserId 1.
- Authenticated user ID was 26.
- Repeated request returned the same data.

## 6. Recommended Remediation
- Enforce server-side authorization checks.
- Verify that the requested basket belongs to the authenticated user.
- Deny unauthorized access with HTTP 403 or an appropriate response.
- Never rely only on unpredictable object identifiers.
- Add automated authorization tests for all user-owned resources.

## 7. Screenshot Evidence
- screenshots/01-idor-cross-user-access.png

## 8. Conclusion
Successfully tested an IDOR/Broken Object Level Authorization issue in the local OWASP Juice Shop environment.

The test demonstrated cross-user basket data access through manipulation of the basket identifier.
