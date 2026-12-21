# Day 9: Nmap NSE Scripts

**Date:** 21 December 2026

## Objective
Learn how to use Nmap Scripting Engine (NSE) scripts for advanced service enumeration.

## Tools Used
- Kali Linux
- Nmap 7.993
- Python HTTP Server

## Practical Tasks

### 1. HTTP Title Detection
Command:
nmap -p 8000 --script http-title 127.0.0.1

Result:
Detected webpage title: Directory listing for /

### 2. HTTP Header Enumeration
Command:
nmap -p 8000 --script http-headers 127.0.0.1

Result:
- Server: SimpleHTTP/0.6 Python/3.14.10
- Content-Type: text/html
- Content-Length: 553

### 3. HTTP Methods Detection
Command:
nmap -p 8000 --script http-methods 127.0.0.1

Result:
Supported methods: GET, HEAD

## Key Learnings
- Understood the purpose of Nmap NSE scripts.
- Learned how to identify webpage titles.
- Enumerated HTTP response headers.
- Identified supported HTTP methods.
- Practised service enumeration on localhost.

## Conclusion
Successfully performed HTTP service enumeration using three Nmap NSE scripts against a locally hosted Python HTTP server.
