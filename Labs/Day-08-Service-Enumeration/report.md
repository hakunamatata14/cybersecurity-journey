# Day 008: Service Enumeration and Banner Grabbing

Date: 20 December 2026

## Objective
Learn service enumeration, version detection and manual banner grabbing.

## Lab Environment
- Operating System: Kali Linux
- Tool: Nmap 7.993
- Target: 127.0.0.1
- Test Service: Python HTTP Server
- Port: 8000

## Exercise 1: Service Enumeration

Command:
ss -tulnp

Observation:
Reviewed listening TCP and UDP sockets and identified
processes associated with available sockets.

## Exercise 2: Nmap Service Version Detection

Command:
nmap -sV -p 8000 127.0.0.1

Results:
- Port: 8000/tcp
- State: Open
- Service: HTTP
- Version: SimpleHTTPServer 0.6
- Python: 3.14.10

## Exercise 3: HTTP Header Inspection

Command:
curl -I http://127.0.0.1:8000

Results:
- HTTP Status: 200 OK
- Server: SimpleHTTP/0.6 Python/3.14.10
- Content-Type: text/html; charset=utf-8
- Content-Length: 553

## Exercise 4: Manual Banner Grabbing

Command:
printf 'HEAD / HTTP/1.0\r\n\r\n' | nc 127.0.0.1 8000

Observation:
Successfully received the HTTP response headers
using Netcat.

## Security Observation

The HTTP Server header reveals software and version
information. Such information disclosure can help
attackers identify technologies and research potential
vulnerabilities.

## Conclusion

Successfully performed local service enumeration,
Nmap version detection, HTTP header inspection and
manual banner grabbing.

All testing was performed against my own localhost
environment.
