# 🎯 Vulnerable Applications for Practice

This document lists recommended applications and platforms for practicing the techniques described in the VAPT Framework. These are categorized by the skill set they help develop.

## 🌐 Web Application Security

### 1. Entry Level (Fundamentals)
- **DVWA (Damn Vulnerable Web App)**: Focuses on the basics of SQLi, XSS, CSRF, and File Upload.
- **bWAPP**: A massive list of vulnerabilities in a single application. Great for broad coverage.
- **OWASP Juice Shop**: The most modern and sophisticated insecure application. Covers everything from basic XSS to complex business logic flaws and JWT attacks.

### 2. API Security
- **vAmAPI**: Specifically designed to practice API vulnerabilities (REST/SOAP).
- **crAPI (completely ridiculous API)**: Excellent for practicing BOLA (Broken Object Level Authorization) and mass assignment.

### 3. Specialized Targets
- **WebGoat**: An intentionally insecure application by OWASP that includes lessons and a structured learning path.
- **PortSwigger Academy**: Not an app you install, but a set of labs that are the gold standard for web security training.

---

## 🖥️ Network & Infrastructure Security

### 1. Classical Targets
- **Metasploitable 2**: The "perfect" target for learning Nmap, Metasploit, and service-based exploitation (SMB, FTP, SSH).
- **Metasploitable 3**: A more modern version that includes a Windows target.

### 2. Active Directory (AD) Practice
- **GOAD (Game of Active Directory)**: A complex, multi-domain AD lab that is widely considered the best for advanced practice.
- **Detection Lab**: Focuses on both the attack and the defense (SIEM/Logging) side of AD.

### 3. OS-Specific Targets
- **VulnHub**: A repository of "Boot-to-Root" VMs. Search for "Easy" or "Medium" boxes to start.
- **Hack The Box (HTB)**: A professional-grade platform with machines that mirror real-world corporate environments.
- **TryHackMe (THM)**: Guided rooms that provide a structured path from beginner to advanced.

---

## 🛠️ Mapping Vulnerabilities to Targets

| Vulnerability | Recommended Target | Tool to Use |
|----------------|-------------------|--------------|
| SQL Injection | DVWA / Juice Shop | sqlmap / Burp Suite |
| XSS (Stored/Reflected) | DVWA / Juice Shop | Burp Suite / XSStrike |
| IDOR | Juice Shop / crAPI | Burp Suite / Arjun |
| SSRF | Juice Shop / crAPI | Burp Suite / Collaborator |
| XXE | DVWA / Juice Shop | Burp Suite / XXEinjector |
| SMB Exploitation | Metasploitable 2 | Metasploit / Nmap |
| Kerberoasting | GOAD / AD Lab | Impacket / BloodHound |
| Pass-the-Hash | GOAD / AD Lab | Mimikatz / CrackMapExec |
| Pivoting | HTB / THM Labs | Chisel / Proxychains |

---

## 🚀 Practice Routine

To build a portfolio-worthy skill set, follow this routine for each target:
1. **Reconnaissance**: Run your `ars.py` script or manual Nmap scans.
2. **Analysis**: Identify the tech stack and potential attack vectors.
3. **Exploitation**: Attempt to gain initial access (PoC).
4. **Privilege Escalation**: Move from user to root/admin.
5. **Documentation**: Write a "Mini-Report" following the `professional-vapt-template.md`.
6. **Clean-up**: Revert the VM to a fresh snapshot.

---

**Remember**: Always practice in a lab environment. Never test applications you do not own or have explicit written permission to test.