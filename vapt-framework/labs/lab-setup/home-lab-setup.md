# 🏠 Professional VAPT Home Lab Setup Guide

This guide provides a step-by-step approach to building a secure, isolated, and professional environment for practicing penetration testing and vulnerability assessment.

## ⚠️ Security Warning
**NEVER** run vulnerable applications on a network that has access to your personal data or the public internet. Your lab must be strictly isolated.

---

## 🏗️ Architecture Overview

The ideal VAPT lab consists of three main segments:
1. **Attacker Machine**: Your "Command & Control" center (Kali/Parrot).
2. **Target Network**: A secluded subnet containing vulnerable machines.
3. **Gateway/Firewall**: A virtual router to manage traffic and isolation.

### Recommended Virtualization
- **VMware Workstation Player/Pro** (Industry standard, excellent network control)
- **VirtualBox** (Free, open-source, good for basic setups)
- **Proxmox** (For dedicated hardware labs)

---

## 🛠️ Step-by-Step Installation

### 1. Host Preparation
- **RAM**: Minimum 16GB (32GB recommended)
- **CPU**: 4+ cores with virtualization enabled (VT-x/AMD-V) in BIOS
- **Storage**: SSD strongly recommended (minimum 100GB free)

### 2. The Attacker Machine
- **OS**: Kali Linux 2024+
- **Network Mode**: **Host-Only** or **Custom VMnet** (Do NOT use Bridged)
- **Key Setup**:
  - Update all packages: `sudo apt update && sudo apt full-upgrade -y`
  - Install custom tools from this project: `git clone <project-url>`
  - Setup Burp Suite Pro/Community

### 3. The Target Environment (The "Victims")
You should install a mix of targets to cover different skill sets:

#### A. Pre-built Vulnerable VMs (VulnHub/HTB)
- **Metasploitable 2/3**: The classic target for network and service exploitation.
- **VulnHub Machines**: Download various "Boot-to-Root" VMs for practice.
- **Windows Server 2019/2022**: For practicing Active Directory attacks (Kerberoasting, BloodHound).

#### B. Web Application Targets
- **DVWA (Damn Vulnerable Web App)**: Great for beginners to intermediate.
- **OWASP Juice Shop**: Modern, sophisticated, and highly vulnerable.
- **bWAPP**: Extensive list of web vulnerabilities.

#### C. Modern Targets
- **Active Directory Lab**: Set up a Domain Controller (DC) and 2-3 joined workstations.
- **Cloud Sandbox**: Use AWS/Azure free tiers to build intentionally misconfigured S3 buckets or Lambda functions.

---

## 🌐 Network Configuration (Crucial)

To prevent "leakage" and accidental attacks on your home network, use **Host-Only Networking**.

### VMware Setup Example:
1. Go to **Edit** $\rightarrow$ **Virtual Network Editor**.
2. Select **VMnet1 (Host-only)**.
3. Ensure **"Connect a host virtual adapter to this network"** is checked.
4. Ensure **"Use local DHCP service"** is checked.
5. Assign all lab VMs (Kali and Targets) to **VMnet1**.

### Resulting Topology:
- **Kali VM**: `192.168.150.10`
- **Metasploitable**: `192.168.150.20`
- **Windows DC**: `192.168.150.30`
- **Juice Shop**: `192.168.150.40`

---

## 🚀 Workflow for New Targets

When adding a new machine to your lab:
1. **Snapshot**: Take a "Fresh Install" snapshot immediately after setup.
2. **Network Check**: Run `nmap -sn 192.168.150.0/24` from Kali to ensure the target is reachable.
3. **Recon**: Start with a full port scan: `nmap -sC -sV -p- <target-ip> -oA initial-scan`.
4. **Exploit**: Follow the methodology in this project.
5. **Reset**: Revert to snapshot once the target is compromised.

---

## 🛠️ Essential Lab Toolset

| Tool | Purpose | Installation |
|------|---------|--------------|
| **Wireshark** | Traffic analysis | Pre-installed in Kali |
| **Burp Suite** | Web proxy | Pre-installed in Kali |
| **Metasploit** | Framework for exploits | `msfconsole` |
| **BloodHound** | AD Graph analysis | `sudo apt install bloodhound` |
| **Hashcat** | Password cracking | `sudo apt install hashcat` |
| **Impacket** | Network protocols | `pip install impacket` |

---

## 📚 Recommended Practice Schedule

- **Week 1**: Network Basics $\rightarrow$ Metasploitable 2 $\rightarrow$ Nmap/Metasploit.
- **Week 2**: Web Basics $\rightarrow$ DVWA $\rightarrow$ SQLi/XSS/IDOR.
- **Week 3**: Advanced Web $\rightarrow$ Juice Shop $\rightarrow$ JWT/SSRF/XXE.
- **Week 4**: Windows/AD $\rightarrow$ Domain Controller $\rightarrow$ Kerberoasting/Pivoting.

---

**Remember**: Your lab is your playground. Be aggressive in your testing, but keep the perimeter tight. Happy hacking!