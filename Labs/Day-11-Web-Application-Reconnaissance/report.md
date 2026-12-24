# Day 11: Web Application Reconnaissance

**Date:** 24 December 2026

## Objective
Learn basic web application reconnaissance and identify website technologies, directories and common web files.

## Tools Used
- Kali Linux
- WhatWeb 0.6.4
- Gobuster 3.8.2
- curl
- Python HTTP Server

## Lab Target
http://127.0.0.1:8000

## Practical Tasks

### 1. Technology Detection Using WhatWeb
Command:
whatweb http://127.0.0.1:8000

Results:
- HTTP Status: 200 OK
- HTTP Server: SimpleHTTP/0.6
- Python Version: 3.14.10
- Target IP: 127.0.0.1

### 2. Directory Enumeration Using Gobuster
Command:
gobuster dir -u http://127.0.0.1:8000 -w /usr/share/wordlists/dirb/common.txt

Results:
- Wordlist entries checked: 4613
- Discovered file: index.html
- HTTP Status: 200 OK
- File Size: 35 bytes

### 3. robots.txt Inspection
Command:
curl -i http://127.0.0.1:8000/robots.txt

Result:
- HTTP Status: 404 Not Found
- robots.txt was not present.

### 4. sitemap.xml Inspection
Command:
curl -i http://127.0.0.1:8000/sitemap.xml

Result:
- HTTP Status: 404 Not Found
- sitemap.xml was not present.

## Key Learnings
- Understanding web application reconnaissance.
- Identifying technologies using WhatWeb.
- Discovering files and directories using Gobuster.
- Understanding robots.txt and sitemap.xml.
- Analysing HTTP response codes.

## Conclusion
Successfully performed basic web reconnaissance against a local test server using WhatWeb, Gobuster and curl.
