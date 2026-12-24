---

## Day 11 — Web Application Reconnaissance
**Date:** 24 December 2026

### Today's Focus
Web application reconnaissance and information gathering.

### What I Learned
- Technology detection using WhatWeb.
- Directory enumeration using Gobuster.
- Understanding robots.txt and sitemap.xml.
- Identifying HTTP status codes.
- Basic web server fingerprinting.

### Commands Practised
- whatweb http://127.0.0.1:8000
- gobuster dir -u http://127.0.0.1:8000 -w /usr/share/wordlists/dirb/common.txt
- curl -i http://127.0.0.1:8000/robots.txt
- curl -i http://127.0.0.1:8000/sitemap.xml

### Practical Work
- Identified Python HTTP server using WhatWeb.
- Discovered index.html using Gobuster.
- Checked robots.txt and sitemap.xml.
- Saved screenshots and documented findings.

### Key Takeaway
Reconnaissance helps security testers understand a web application's technologies and exposed resources before vulnerability assessment.

### Next Topic
Introduction to web application vulnerabilities.
