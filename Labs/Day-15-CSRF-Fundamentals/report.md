# Day 15 – CSRF Fundamentals

## Objective
Understand Cross-Site Request Forgery (CSRF), browser authentication, JWT tokens, cookies, and authentication requirements for state-changing API requests.

## Lab Environment
- Operating System: Kali Linux
- Application: OWASP Juice Shop
- Target: `http://127.0.0.1:3000`
- Interception and testing: Burp Suite Community Edition
- Browser: Firefox

## Concepts Learned

- **CSRF:** An attack that tricks an authenticated user's browser into sending an unwanted request to a website.
- **Cookie:** Browser storage used to maintain website state or authentication.
- **JWT:** A token commonly used to authenticate API requests.
- **Authorization header:** Sends credentials using the Bearer token scheme.
- **SameSite:** Cookie attribute that controls when browsers send cookies in cross-site contexts.

## Practical Tests and Observations

### 1. Login Response
- Endpoint: `POST /rest/user/login`
- Result: `HTTP 200 OK`
- Observation: The application returned a JWT inside its JSON response.

### 2. Cookie Security Attributes
The browser's `token` cookie showed:

| Attribute | Observed value |
|---|---|
| HttpOnly | false |
| Secure | false |
| SameSite | N/A |

Security observation: JavaScript may be able to access the token cookie. The cookie was also not restricted to HTTPS through the Secure attribute. No explicit SameSite value was visible.

### 3. Authenticated Basket Request
- Endpoint: `GET /rest/basket/6`
- With Bearer Authorization: `HTTP 200 OK`
- Without Authorization: `HTTP 401 Unauthorized`

Observation: The tested endpoint required a correctly formatted Bearer Authorization header.

### 4. State-Changing Basket Request
- Endpoint: `POST /api/BasketItems/`
- Purpose: Add a product to the user's basket.
- Authorization header: Present.
- Origin header: Present.
- Content-Type: `application/json`
- CSRF-specific token: Not visible in the captured request.

### 5. Missing Authorization Test
After removing the Authorization header:

- Result: `HTTP 401 Unauthorized`
- Error: `credentials_bad_format`

Observation: The application rejected the request without Bearer authentication.

### 6. Authenticated Duplicate Basket Test
After restoring the Authorization header, the request returned:

- Result: `HTTP 500 Internal Server Error`
- Error: `SequelizeUniqueConstraintError`
- Details: Duplicate ProductId and BasketId values.

Observation: The authenticated request reached the database insertion operation, but the database rejected the duplicate basket item.

## Security Analysis

The tested API endpoints required a Bearer token in the Authorization header. A traditional cross-site HTML form cannot freely set this custom header.

The presence of a token cookie with HttpOnly=false, Secure=false, and no visible SameSite setting creates separate security concerns, especially around JavaScript access and cookie transport.

However, these observations alone do not establish that the application is vulnerable to CSRF. A complete CSRF assessment would also require examining browser cross-site behavior, CORS policy, and the server's authentication handling.

## Final Conclusion

Successfully studied CSRF fundamentals, JWT authentication, cookie attributes, and state-changing API requests using Burp Suite.

**Result: No CSRF vulnerability confirmed during this lab.**

The tests demonstrated that the inspected endpoints rejected requests without the Bearer Authorization header.

## Evidence

1. `screenshots/01-login-response.png`
2. `screenshots/02-cookie-security.png`
3. `screenshots/03-missing-authorization.png`
4. `screenshots/04-basket-post-request.png`
5. `screenshots/05-duplicate-basket-error.png`

## Tools Used
- Kali Linux
- OWASP Juice Shop
- Burp Suite Community Edition
- Firefox Developer Tools

## Skills Practiced
- HTTP request and response analysis
- JWT authentication inspection
- Cookie security analysis
- Burp Suite Repeater
- CSRF testing fundamentals
- API authentication testing

