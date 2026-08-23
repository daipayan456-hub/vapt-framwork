#!/usr/bin/env python3
import subprocess
import argparse
import os
import json
from datetime import datetime

"""
🚀 Advanced Recon Automation Script (ARS)
Part of the Enterprise VAPT Framework Portfolio Project.

This script orchestrates multiple reconnaissance tools to provide a structured
initial view of a target's attack surface. It demonstrates automation skills,
tool integration, and data structuring for security analysts.

Features:
- Subdomain enumeration using subfinder
- HTTP probing using httpx
- Port scanning using nmap
- Technology detection using whatweb
- Structured JSON output for further analysis
"""

class ReconEngine:
    def __init__(self, domain, output_dir):
        self.domain = domain
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.target_dir = os.path.join(output_dir, f"{domain}_{self.timestamp}")

        # Ensure output directory exists
        os.makedirs(self.target_dir, exist_ok=True)

        self.results = {
            "target": domain,
            "timestamp": self.timestamp,
            "subdomains": [],
            "live_hosts": [],
            "services": [],
            "tech_stack": {}
        }

    def log(self, message):
        print(f"[*] {message}")

    def run_cmd(self, cmd):
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
            return result.stdout
        except subprocess.TimeoutExpired:
            self.log(f"TIMEOUT: {cmd}")
            return ""
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            return ""

    def enumerate_subdomains(self):
        self.log("Running subdomain enumeration (subfinder)...")
        output_file = os.path.join(self.target_dir, "subdomains.txt")
        cmd = f"subfinder -d {self.domain} -silent -o {output_file}"
        self.run_cmd(cmd)

        if os.path.exists(output_file):
            with open(output_file, 'r') as f:
                self.results["subdomains"] = [line.strip() for line in f if line.strip()]
        self.log(f"Found {len(self.results['subdomains'])} subdomains.")

    def probe_live_hosts(self):
        if not self.results["subdomains"]:
            self.log("No subdomains found, skipping probe.")
            return

        self.log("Probing for live hosts (httpx)...")
        # Combine subdomains into a newline-separated string for httpx
        subs_file = os.path.join(self.target_dir, "subdomains.txt")
        output_file = os.path.join(self.target_dir, "live_hosts.txt")

        cmd = f"httpx -l {subs_file} -silent -o {output_file}"
        self.run_cmd(cmd)

        if os.path.exists(output_file):
            with open(output_file, 'r') as f:
                self.results["live_hosts"] = [line.strip() for line in f if line.strip()]
        self.log(f"Found {len(self.results['live_hosts'])} live hosts.")

    def scan_services(self):
        if not self.results["live_hosts"]:
            self.log("No live hosts found, skipping service scan.")
            return

        self.log("Scanning services for top live hosts (nmap)...")
        # Scan only top 10 live hosts to avoid extreme runtimes in demo
        target_list = self.results["live_hosts"][:10]

        for host in target_list:
            self.log(f"Scanning {host}...")
            # Fast scan for common ports
            cmd = f"nmap -sV -T4 --top-ports 100 {host}"
            scan_res = self.run_cmd(cmd)
            self.results["services"][host] = scan_res

    def detect_tech(self):
        if not self.results["live_hosts"]:
            self.log("No live hosts found, skipping tech detection.")
            return

        self.log("Detecting technology stacks (whatweb)...")
        for host in self.results["live_hosts"][:10]:
            self.log(f"Analyzing {host}...")
            cmd = f"whatweb -a 3 {host}"
            tech_res = self.run_cmd(cmd)
            self.results["tech_stack"][host] = tech_res

    def save_results(self):
        json_file = os.path.join(self.target_dir, "recon_results.json")
        with open(json_file, 'w') as f:
            json.dump(self.results, f, indent=4)
        self.log(f"Final results saved to {json_file}")

    def execute_all(self):
        self.enumerate_subdomains()
        self.probe_live_hosts()
        self.scan_services()
        self.detect_tech()
        self.save_results()
        self.log("Reconnaissance cycle complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Enterprise Recon Automation Script")
    parser.add_argument("-d", "--domain", required=True, help="Target domain to scan")
    parser.add_argument("-o", "--output", default="./outputs", help="Output directory")

    args = parser.parse_args()

    engine = ReconEngine(args.domain, args.output)
    engine.execute_all()
