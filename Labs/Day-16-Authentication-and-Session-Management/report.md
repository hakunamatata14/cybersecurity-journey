k# Day 16 – Authentication and Session Management

## 1. Objective

Understand authentication, authorization, JWT structure, and session management through practical security testing using OWASP Juice Shop and Burp Suite.

## 2. Lab Environment

- Operating System: Kali Linux
- Vulnerable Application: OWASP Juice Shop
- Browser: Firefox
- Security Testing Tool: Burp Suite Community Edition
- Programming Language: Python 3
- Target URL: http://127.0.0.1:3000

## 3. Concepts Covered

- Authentication vs Authorization
- Login request and response analysis
- JSON Web Tokens (JWT)
- JWT Header, Payload and Signature
- JWT claims
- Session management
- Session invalidation
- Authentication security testing

## 4. Practical Tasks

### Task 1: Authentication Testing

Captured the login request using Burp Suite HTTP History.

Endpoint:
`POST /rest/user/login`

Failed login:
- HTTP Status: 401 Unauthorized
- Response: Invalid email or password.
- Authentication unsuccessful.

Successful login:
- HTTP Status: 200 OK
- Response Content-Type: application/json
- Authentication token returned.
- User information returned.

### Task 2: JWT Analysis

Decoded the JWT locally using a custom Python script.

JWT Header:
- Token Type: JWT
- Algorithm: RS256

JWT Payload:
- User ID field present.
- Email field present.
- Role field present.
- Password field present.
- TOTP secret field present.
- Issued-at (iat) claim present.
- Expiry (exp) claim absent.

Important:
The JWT payload contained password-related and TOTP-related fields. These fields should not be unnecessarily exposed in client-readable authentication tokens.

The token was decoded locally. Cryptographic signature verification was not performed.

### Task 3: Session Invalidation Testing

Captured an authenticated request:

`GET /rest/basket/6`

Before logout:
- HTTP Status: 200 OK
- Authenticated basket request succeeded.

After logout:
- Replayed the previously captured request using its original Authorization header.
- HTTP Status: 200 OK
- Basket information was still returned.

Observation:
The previously captured Bearer token remained usable after browser logout.

This suggests that logout may not immediately invalidate the issued JWT. Further testing is required to establish the application's server-side token revocation behavior.

## 5. Security Observations

1. The application returned HTTP 401 for an unsuccessful login.
2. Successful authentication returned a JWT.
3. The JWT used the RS256 algorithm.
4. Password-related and TOTP-related fields were present in the decoded payload.
5. No standard JWT expiry (`exp`) claim was observed.
6. The previously captured token remained usable after browser logout.
7. JWT decoding alone does not establish signature validity or exploitability.

## 6. Security Findings

### Finding 1: Sensitive Fields in JWT Payload

Severity: Requires further assessment.

Description:
The decoded JWT payload contained password-related and TOTP-related fields.

Recommendation:
Avoid including password hashes, TOTP secrets, or unnecessary sensitive information in client-readable JWT claims.

### Finding 2: JWT Expiration Claim Not Observed

Severity: Requires further assessment.

Description:
The decoded JWT payload did not contain a standard `exp` claim.

Recommendation:
Implement an appropriate token expiration policy and enforce session lifetime limits.

### Finding 3: Previously Issued Token Works After Logout

Severity: Requires further assessment.

Description:
A previously captured Bearer token continued to access the basket endpoint after browser logout.

Recommendation:
Consider server-side token revocation, short-lived access tokens, or another appropriate session invalidation mechanism.

Note:
These are preliminary security observations. Further verification is required before reporting them as confirmed vulnerabilities.

## 7. Evidence and Screenshots

- Screenshot 01: Login request.
- Screenshot 02: Failed login response.
- Screenshot 03: Successful login response.
- Screenshot 04: JWT decoding script.
- Screenshot 05: JWT analysis.
- Screenshot 06: JWT claims and security checks.
- Screenshot 07: Authenticated request before logout.
- Screenshot 08: Replayed request after logout.

All screenshots must be checked for exposed passwords, JWTs, cookies, and authorization headers before publishing.

## 8. Tools Used

- Kali Linux
- OWASP Juice Shop
- Burp Suite Community Edition
- Firefox
- Python 3

## 9. Conclusion

Completed practical testing of authentication and session management in OWASP Juice Shop.

Learned how to capture login requests, analyse authentication responses, decode JWTs locally, identify token claims, and test session behavior after logout.

Observed several areas requiring further security assessment, including sensitive JWT claims, missing expiry claims, and token persistence after logout.

Day 16 completed.
