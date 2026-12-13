# Day 4 Lab — Linux Networking Fundamentals

**Date:** 13 December 2026

## Objective
Understand basic Linux networking, IP addresses, MAC addresses, DNS, routing, and network sockets.

## Environment
- Operating System: Kali Linux
- Virtualization: VirtualBox NAT

## Commands Practised
- `ip a`
- `hostname`
- `hostname -I`
- `ip link show`
- `ping -c 4 8.8.8.8`
- `ping -c 4 google.com`
- `ip route`
- `ss -tuln`
- `ss -tulnp`

## Observations
- Hostname: kali
- Network interface: eth0
- IPv4 address: 10.0.2.15/24
- MAC address: 08:00:27:c0:52:5e
- Default gateway: 10.0.2.2
- Ping to 8.8.8.8: 4 packets received, 0% packet loss.
- Ping to google.com: DNS resolution successful, 4 packets received, 0% packet loss.
- `ss -tuln` displayed a UDP mDNS socket on port 5353.
- `ss -tulnp` identified Chrome as the process using that socket.

## Key Concepts
- IP address identifies a device on an IP network.
- MAC address identifies a network interface at the link layer.
- DNS translates domain names into IP addresses.
- Default gateway forwards traffic outside the local network.
- Ports identify application and service endpoints.
- TCP and UDP are transport-layer protocols.

## Key Takeaway
Learned how to inspect network interfaces, test connectivity, check DNS resolution, view routing information, and identify network sockets using Linux commands.

## Next Topic
Introduction to Nmap and basic network scanning in an authorized lab.
