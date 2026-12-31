## Day 17 – Broken Access Control and IDOR

**Topics Covered:**
- Authentication vs Authorization
- Broken Access Control
- Insecure Direct Object Reference (IDOR)
- Horizontal Privilege Escalation
- Resource Ownership Validation
- Burp Suite Repeater

**Practical Work:**
- Captured authenticated basket API request.
- Tested own basket access.
- Manipulated basket IDs using Burp Repeater.
- Compared authenticated user ID 26 with basket owner ID 1.
- Retrieved another user's basket data.
- Repeated the request to confirm consistent behavior.

**Finding:**
- Potential IDOR vulnerability in `GET /rest/basket/:id`.
- HTTP 200 OK returned another user's basket information.
- Recommended server-side ownership validation.

**Evidence:**
- `Labs/Day-17-Broken-Access-Control-and-IDOR/screenshots/01-idor-cross-user-access.png`

**Status:** Completed
