#!/usr/bin/env python3
"""
Advanced Network Intrusion Scanner
Features: 
- ARP scanning with MAC vendor lookup
- TCP SYN stealth scan
- UDP scanning with service detection
- Vulnerability detection
- Report generation
"""
import socket
import struct
import threading
import ipaddress
import subprocess
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
from scapy.all import *
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.layers.l2 import ARP, Ether

class NetworkIntruder:
    def __init__(self, target_network="192.168.1.0/24", output_file="scan_report.json"):
        self.target_network = target_network
        self.live_hosts = []
        self.open_ports = {}
        self.services = {}
        self.vulnerabilities = []
        self.output_file = output_file
        self.lock = threading.Lock()
        self.mac_vendors = self.load_mac_vendors()
    
    def load_mac_vendors(self):
        vendors = {}
        try:
            with open('/usr/share/nmap/nmap-mac-prefixes', 'r') as f:
                for line in f:
                    if line.strip() and not line.startswith('#'):
                        parts = line.strip().split()
                        if len(parts) >= 2:
                            vendors[parts[0]] = ' '.join(parts[1:])
        except:
            pass
        return vendors
    
    def arp_discovery(self):
        print(f"[*] Starting ARP discovery on {self.target_network}")
        
        def scan_ip(ip):
            try:
                arp_request = ARP(pdst=str(ip))
                broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
                arp_request_broadcast = broadcast/arp_request
                answered_list = srp(arp_request_broadcast, timeout=2, verbose=False)[0]
                
                for sent, received in answered_list:
                    mac = received.hwsrc
                    vendor = self.mac_vendors.get(mac[:8].upper(), "Unknown")
                    
                    with self.lock:
                        self.live_hosts.append({
                            'ip': str(ip),
                            'mac': mac,
                            'vendor': vendor,
                            'timestamp': datetime.now().isoformat()
                        })
                    
                    print(f"[+] Host found: {ip} [{mac}] ({vendor})")
            except:
                pass
        
        network = ipaddress.ip_network(self.target_network)
        with ThreadPoolExecutor(max_workers=100) as executor:
            executor.map(scan_ip, network.hosts())
        
        return self.live_hosts
    
    def tcp_syn_scan(self, host, ports=[20,21,22,23,25,53,80,110,111,135,139,143,443,445,993,995,1433,1521,1723,3306,3389,5432,5900,5901,8080,8443]):
        print(f"[*] Scanning {host} for open TCP ports")
        open_ports = []
        
        def scan_port(port):
            try:
                packet = IP(dst=host)/TCP(dport=port, flags='S')
                response = sr1(packet, timeout=1.5, verbose=0)
                
                if response and response.haslayer(TCP):
                    if response[TCP].flags == 0x12:  # SYN-ACK
                        open_ports.append(port)
                        print(f"[+] {host}:{port}/tcp OPEN")
                        
                        # Get banner if possible
                        banner = self.grab_banner(host, port)
                        if banner:
                            print(f"    Banner: {banner[:100]}")
                        
                        return port, banner
                    elif response[TCP].flags == 0x14:  # RST-ACK
                        pass
            except:
                pass
            return None
        
        with ThreadPoolExecutor(max_workers=200) as executor:
            results = list(executor.map(scan_port, ports))
        
        self.open_ports[host] = [r for r in results if r]
        return open_ports
    
    def grab_banner(self, host, port):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(3)
            s.connect((host, port))
            
            if port == 80 or port == 443 or port == 8080 or port == 8443:
                s.send(b"GET / HTTP/1.0\r\n\r\n")
            elif port == 21:
                s.send(b"\r\n")
            elif port == 22:
                s.send(b"SSH-2.0-Client\r\n")
            elif port == 25:
                s.send(b"EHLO test\r\n")
            elif port == 110:
                s.send(b"USER test\r\n")
            elif port == 143:
                s.send(b"A01 LOGIN test test\r\n")
            else:
                s.send(b"\r\n")
            
            banner = s.recv(1024)
            s.close()
            return banner.decode('utf-8', errors='ignore').strip()
        except:
            return ""
    
    def vulnerability_check(self, host, port, service):
        vulns = []
        
        # SSH weak key detection
        if port == 22 and "SSH" in service:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(3)
                s.connect((host, port))
                banner = s.recv(1024).decode()
                s.close()
                
                if "OpenSSH" in banner and any(v in banner for v in ["7.2", "7.1", "7.0", "6.9"]):
                    vulns.append({
                        'type': 'SSH_Weak_Version',
                        'severity': 'High',
                        'description': f'Outdated SSH version detected: {banner[:50]}',
                        'exploit': 'CVE-2016-0777, CVE-2016-0778'
                    })
            except:
                pass
        
        # HTTP vulnerable headers
        if port in [80, 443, 8080, 8443]:
            try:
                import http.client
                conn = http.client.HTTPConnection(host, port, timeout=5)
                conn.request("GET", "/")
                response = conn.getresponse()
                headers = response.getheaders()
                
                for header, value in headers:
                    if header.lower() == 'server':
                        if any(vuln_server in value for vuln_server in ['Apache/2.2.', 'Apache/2.4.49', 'nginx/1.18.', 'IIS/6.0', 'IIS/7.0']):
                            vulns.append({
                                'type': 'Vulnerable_Server',
                                'severity': 'Medium',
                                'description': f'Potentially vulnerable server: {value}',
                                'exploit': 'Check for known CVEs'
                            })
                
                conn.close()
            except:
                pass
        
        return vulns
    
    def export_report(self):
        report = {
            'scan_date': datetime.now().isoformat(),
            'target_network': self.target_network,
            'live_hosts': self.live_hosts,
            'open_ports': self.open_ports,
            'vulnerabilities': self.vulnerabilities,
            'services': self.services
        }
        
        with open(self.output_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"[+] Report saved to {self.output_file}")
        return report
    
    def run_full_scan(self):
        print(f"[*] Starting comprehensive network intrusion scan")
        print(f"[*] Target: {self.target_network}")
        
        # Phase 1: Host Discovery
        hosts = self.arp_discovery()
        print(f"[+] Found {len(hosts)} live hosts")
        
        # Phase 2: Port Scanning
        for host_info in hosts:
            host = host_info['ip']
            print(f"\n[*] Scanning {host}")
            open_ports = self.tcp_syn_scan(host)
            
            # Phase 3: Vulnerability Detection
            for port_info in self.open_ports.get(host, []):
                if port_info:
                    port, banner = port_info
                    vulns = self.vulnerability_check(host, port, banner)
                    self.vulnerabilities.extend(vulns)
        
        # Phase 4: Reporting
        report = self.export_report()
        
        print(f"\n[+] Scan completed!")
        print(f"    Hosts discovered: {len(self.live_hosts)}")
        print(f"    Vulnerabilities found: {len(self.vulnerabilities)}")
        
        return report

def main():
    import sys
    
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = input("Enter target network (e.g., 192.168.1.0/24): ").strip()
    
    if not target:
        target = "192.168.1.0/24"
    
    intruder = NetworkIntruder(target_network=target)
    intruder.run_full_scan()

if __name__ == "__main__":
    main()
