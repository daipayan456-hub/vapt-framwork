# 🔒 Enterprise VAPT Framework - Portfolio Project

A comprehensive Vulnerability Assessment and Penetration Testing (VAPT) framework designed for professional security analysts. This project demonstrates advanced offensive security techniques across web applications and network infrastructure.

## 🎯 Project Overview

This project showcases:
- **Web Application Penetration Testing** (OWASP Top 10 + beyond)
- **Network Infrastructure Testing** (Active Directory, lateral movement, pivoting)
- **Automated Reconnaissance & Exploitation**
- **Professional Report Generation**
- **Custom Tool Development**

## 📁 Project Structure

```
vapt-project/
├── README.md                          # This file
├── methodology/                       # Testing methodologies
│   ├── web-pentest-methodology.md
│   ├── network-pentest-methodology.md
│   └── reporting-standards.md
├── tools/                            # Custom security tools
│   ├── web/                          # Web app testing scripts
│   ├── network/                      # Network testing scripts
│   └── recon/                        # Reconnaissance automation
├── wordlists/                        # Custom wordlists
├── exploits/                         # Proof-of-concept exploits
├── reports/                          # Sample VAPT reports
│   ├── templates/
│   └── sample-reports/
├── labs/                             # Lab setup guides
│   ├── home-lab-setup.md
│   └── vulnerable-apps.md
├── cheatsheets/                      # Quick reference guides
│   ├── nmap-cheatsheet.md
│   ├── burp-suite-cheatsheet.md
│   └── metasploit-cheatsheet.md
└── case-studies/                     # Detailed case studies
```

## 🚀 Quick Start

### Prerequisites
- **OS**: Kali Linux 2024+ (or Parrot OS)
- **RAM**: Minimum 8GB (16GB recommended)
- **Tools**: See [tools/README.md](tools/README.md)

### Setup
```bash
git clone https://github.com/daipayan456-hub/vapt-framwork
cd vapt-project
chmod +x tools/**/*.sh tools/**/*.py
pip3 install -r tools/requirements.txt
```

## 🎓 Skills Demonstrated

### Web Application Security
- ✅ SQL Injection (SQLi) - Union, Boolean, Time-based, Error-based
- ✅ Cross-Site Scripting (XSS) - Reflected, Stored, DOM-based
- ✅ Cross-Site Request Forgery (CSRF)
- ✅ Server-Side Request Forgery (SSRF)
- ✅ XML External Entity (XXE) Injection
- ✅ Remote Code Execution (RCE)
- ✅ Local/Remote File Inclusion (LFI/RFI)
- ✅ Insecure Direct Object References (IDOR)
- ✅ Authentication & Session Management flaws
- ✅ API Security Testing (REST, GraphQL)
- ✅ JWT Token manipulation
- ✅ Business Logic vulnerabilities

### Network Security
- ✅ Active Directory enumeration & exploitation
- ✅ Kerberoasting & AS-REP Roasting
- ✅ Pass-the-Hash (PtH) & Pass-the-Ticket (PtT)
- ✅ Lateral movement techniques
- ✅ Privilege escalation (Windows & Linux)
- ✅ Pivoting & tunneling
- ✅ Network sniffing & MITM attacks
- ✅ SMB, LDAP, DNS, RDP exploitation
- ✅ Wireless network testing

## 🛠️ Tools Used

| Category | Tools |
|----------|-------|
| **Reconnaissance** | Nmap, Masscan, Amass, Subfinder, theHarvester |
| **Web Testing** | Burp Suite Pro, OWASP ZAP, Nikto, sqlmap, ffuf |
| **Network** | Metasploit, Cobalt Strike concepts, CrackMapExec, BloodHound |
| **Exploitation** | Metasploit, SearchSploit, custom scripts |
| **Post-Exploitation** | Mimikatz, PowerView, LinPEAS, WinPEAS |
| **Reporting** | Dradis, Serpico, custom templates |

## 📚 Learning Path

1. **Setup your lab** → [labs/home-lab-setup.md](labs/home-lab-setup.md)
2. **Learn methodology** → [methodology/](methodology/)
3. **Practice on vulnerable apps** → [labs/vulnerable-apps.md](labs/vulnerable-apps.md)
4. **Use custom tools** → [tools/](tools/)
5. **Study case studies** → [case-studies/](case-studies/)
6. **Generate professional reports** → [reports/](reports/)

## 🏆 Portfolio Highlights

This project demonstrates:
- **Professional-grade documentation**
- **Automated testing frameworks**
- **Custom exploit development**
- **Real-world attack scenarios**
- **Comprehensive reporting skills**
- **Industry best practices**

## ⚖️ Legal Disclaimer

This project is for **educational purposes and authorized testing only**. Only use these techniques on:
- Systems you own
- Systems with explicit written permission
- Designated lab environments

Unauthorized access to computer systems is illegal under various laws including:
- Computer Fraud and Abuse Act (CFAA) - USA
- Information Technology Act - India
- Computer Misuse Act - UK
- Similar laws worldwide

## 📜 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## 📞 Contact

Your Name - [your.email@example.com](mailto:your.email@example.com)
LinkedIn: [your-profile](https://linkedin.com/in/your-profile)
GitHub: [your-github](https://github.com/your-github)

---

**⚠️ Remember: With great power comes great responsibility. Always get proper authorization before testing!**
