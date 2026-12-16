# Day 007 – Network Discovery and Host Enumeration

**Date:** 16 December 2026

## Objective

Learn how to discover active hosts on a network using Nmap and inspect neighbour information in Kali Linux.

## Environment

* Operating System: Kali Linux
* Network Interface: eth0
* IP Address: 10.0.2.15
* Subnet: 10.0.2.0/24
* Gateway: 10.0.2.2
* Network Type: VirtualBox NAT

## Commands Practised

### 1. Network Configuration

```bash
ip -4 addr show eth0
ip route
```

### 2. Host Discovery

```bash
sudo nmap -sn 10.0.2.0/24
```

**Result:** 256 IP addresses scanned; 3 hosts found up.

### 3. Save Scan Results

```bash
sudo nmap -sn 10.0.2.0/24 -oN day7-discovery.txt
cat day7-discovery.txt
```

### 4. ARP Host Discovery

```bash
sudo nmap -sn -PR 10.0.2.0/24
```

**Result:** 3 hosts discovered.

### 5. Neighbour Table

```bash
ip neigh
```

Inspected IPv4 and IPv6 neighbour entries and their states.

## Key Learnings

* Understood network discovery and host enumeration.
* Learned CIDR notation and /24 subnet basics.
* Used Nmap's -sn option for host discovery.
* Used -PR for ARP-based discovery.
* Saved Nmap scan output using -oN.
* Learned REACHABLE and STALE neighbour states.
* Understood the difference between host discovery and port scanning.

## Lab Result

Successfully discovered 3 active hosts in the VirtualBox NAT subnet.

## Security Note

All scanning was performed on my own VirtualBox NAT lab network.
