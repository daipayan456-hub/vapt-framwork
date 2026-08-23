# 🔍 Nmap Cheatsheet - Quick Reference

## Essential Nmap Commands for VAPT

### Host Discovery
```bash
# Ping scan (host discovery only)
nmap -sn 192.168.1.0/24

# ARP discovery on local network
nmap -sn -PR 192.168.1.0/24

# Disable host discovery (treat all hosts as up)
nmap -Pn 192.168.1.0/24
```

### Port Scanning
```bash
# Scan top 1000 ports
nmap 192.168.1.1

# Scan specific ports
nmap -p 80,443,8080 192.168.1.1

# Scan all 65535 ports
nmap -p- 192.168.1.1

# Scan top N ports
nmap --top-ports 1000 192.168.1.1

# Fast scan (100 most common ports)
nmap -F 192.168.1.1
```

### Service & Version Detection
```bash
# Service version detection
nmap -sV 192.168.1.1

# Service + OS detection + default scripts
nmap -sC -sV -O 192.168.1.1

# Aggressive scan (OS, version, scripts, traceroute)
nmap -A 192.168.1.1
```

### NSE Scripts
```bash
# Default scripts
nmap -sC 192.168.1.1

# Specific script categories
nmap --script=vuln 192.168.1.1
nmap --script=exploit 192.168.1.1
nmap --script=auth 192.168.1.1
nmap --script=discovery 192.168.1.1

# Specific scripts
nmap --script=http-enum 192.168.1.1
nmap --script=smb-vuln-ms17-010 192.168.1.1
```

### Timing & Performance
```bash
# T0 (Paranoid) - T5 (Insane)
nmap -T0 192.168.1.1    # Very slow, IDS evasion
nmap -T4 192.168.1.1    # Aggressive (default for CTF)
nmap -T5 192.168.1.1    # Insane (very fast, may miss things)

# Custom timing
nmap --min-rate 1000 --max-retries 1 192.168.1.1
```

### Output Formats
```bash
# Normal output
nmap 192.168.1.1 -oN scan.txt

# XML output (for tools like Metasploit)
nmap 192.168.1.1 -oX scan.xml

# Grepable output
nmap 192.168.1.1 -oG scan.gnmap

# All formats at once
nmap 192.168.1.1 -oA scan_basename
```

### Stealth / Firewall Evasion
```bash
# SYN scan (stealth, default with root)
sudo nmap -sS 192.168.1.1

# FIN scan (bypass stateless firewalls)
nmap -sF 192.168.1.1

# NULL scan
nmap -sN 192.168.1.1

# Xmas scan
nmap -sX 192.168.1.1

# Fragment packets
nmap -f 192.168.1.1

# Decoy scan
nmap -D RND:10 192.168.1.1

# Spoof source port
nmap --source-port 53 192.168.1.1

# Randomize host order
nmap --randomize-hosts 192.168.1.0/24
```

### Common Web Application Scans
```bash
# HTTP enumeration
nmap -p 80,443 --script=http-enum 192.168.1.1

# HTTP methods
nmap -p 80 --script=http-methods 192.168.1.1

# HTTP title extraction
nmap -p 80 --script=http-title 192.168.1.1

# Find WordPress sites
nmap -p 80 --script=http-wordpress-enum 192.168.1.1
```

### SMB Specific Scans
```bash
# SMB enumeration
nmap -p 445 --script=smb-enum-shares,smb-enum-users 192.168.1.1

# SMB vulnerabilities
nmap -p 445 --script=smb-vuln-* 192.168.1.1

# EternalBlue check
nmap -p 445 --script=smb-vuln-ms17-010 192.168.1.1
```

### Useful One-Liners
```bash
# Quick full TCP scan with service detection
nmap -sC -sV -p- -T4 -oA full_scan 192.168.1.1

# Fast scan of entire /24 network
nmap -sn 192.168.1.0/24 | grep "Nmap scan"

# UDP scan (slow, use top ports)
sudo nmap -sU --top-ports 100 -T4 192.168.1.1

# Extract just IPs from scan results
nmap -sn 192.168.1.0/24 | grep "Nmap scan" | awk '{print $5}'
```

### Tips & Best Practices
1. **Always run with `-sC -sV`** for service and script scanning
2. **Save scans** with `-oA` for later analysis
3. **Start with fast scans** then dig deeper on interesting ports
4. **Use `--open`** to only show open ports (cleaner output)
5. **Combine with other tools**: `masscan` for initial discovery, `nmap` for detail
6. **Watch for IDS/IPS** - slow down with `-T2` or use `--scan-delay`

---

**⚠️ Legal**: Only scan systems you own or have explicit written permission to test.