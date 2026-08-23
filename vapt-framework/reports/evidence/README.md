# 📸 Evidence Documentation Standards

This directory is used to store raw evidence captured during a VAPT engagement. Proper evidence collection is critical for the "Proof of Concept" (PoC) sections of the final report.

## Evidence Collection Requirements

Each piece of evidence must be:
- **Dated**: Timestamps should be visible in screenshots.
- **Unique**: Each file must have a unique ID (e.g., `EVID-001`, `EVID-002`).
- **Unmodified**: Raw logs and screenshots should not be edited (except for redacting PII).
- **Referenced**: Linked directly to a finding in the report.

## Recommended File Formats

| Evidence Type | Format | Tool Used |
|--------------|--------|-----------|
| Screenshots | .png / .jpg | scrot, Burp Suite, Snipping Tool |
| HTTP Traffic | .txt / .html | Burp Suite (Copy to file), Wireshark |
| Tool Output | .txt / .json | Nmap, sqlmap, ffuf |
| Video PoCs | .mp4 / .mov | OBS Studio, Loom |
| PCAP Files | .pcap | Wireshark, tcpdump |

## Directory Structure Example

```
evidence/
├── FINDING-001/
│   ├── EVID-001_sql_error.png
│   ├── EVID-002_data_dump.txt
│   └── EVID-003_request_response.html
├── FINDING-002/
│   └── EVID-004_admin_access.png
└── ...
```

## Redaction Guidelines

Before including evidence in a final report:
1. **Mask PII**: Use a blur or black box over real customer emails, passwords, and phone numbers.
2. **Hide Internal IPs**: If required by the ROE, mask internal network details.
3. **Remove Personal Info**: Ensure your own username or home path is not visible in terminal screenshots.

---
**Note**: This folder remains empty in the template and should be populated during each individual engagement.