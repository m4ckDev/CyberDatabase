#!/usr/bin/env python3
"""
WiFi Apocalypse - Create hundreds of fake APs to overwhelm scanners
Because who doesn't love seeing "FBI_SURVEILLANCE_VAN_47" in their WiFi list?
"""

import subprocess
import random
import threading
import time
import os

class WiFiApocalypse:
    def __init__(self, interface="wlan1"):
        self.interface = interface
        self.running = False
        
        self.ssid_templates = [
            "FBI_SURVEILLANCE_VAN_{}", "NSA_MONITOR_{}", "POLICE_DEPT_{}",
            "VIRUS_DETECTED_{}", "YOUR_PHONE_HACKED_{}", "STOP_WHAT_YOURE_DOING_{}",
            "TARGET_WIFI_{}", "SECURITY_BREACH_{}", "VIRUS_ALERT_{}",
            "YOUR_DATA_STOLEN_{}", "CYBER_POLICE_{}", "INTERPOL_{}",
            "MALWARE_NETWORK_{}", "RANSOMWARE_{:04d}", "TROJAN_HORSE_{}",
            "ZOMBIE_NET_{}", "BOTNET_CONTROL_{}", "SPYWARE_{}",
            "STOLEN_IDENTITY_{}", "CREDIT_CARD_THIEF_{}", "BANK_HACK_{}",
            "GOV_TRACKING_{}", "SATELLITE_MONITOR_{}", "DRONE_CONTROL_{}",
            "NEIGHBOR_IS_WATCHING_{}", "EX_BOYFRIEND_STALKER_{}",
            "FREE_INTERNET_{}", "GUEST_WIFI_{}", "STARBUCKS_FREE_{}",
            "AIRPORT_FREE_WIFI_{}", "HOTEL_GUEST_{}", "MCDONALDS_FREE_{}",
            "GOOGLE_FREE_WIFI_{}", "FACEBOOK_FREE_{}"
        ]
    
    def create_monitor_mode(self):
        try:
            subprocess.run(["sudo", "airmon-ng", "start", self.interface], 
                         capture_output=True)
            time.sleep(2)
            return True
        except:
            return False
    
    def generate_mac(self):
        return ":".join([f"{random.randint(0, 255):02x}" for _ in range(6)])
    
    def create_fake_ap(self, ssid, channel=None, mac=None):
        if channel is None:
            channel = random.randint(1, 11)
        
        if mac is None:
            mac = self.generate_mac()
        
        cmd = [
            "sudo", "airbase-ng",
            "-e", ssid,
            "-c", str(channel),
            "-a", mac,
            self.interface + "mon"
        ]
        
        try:
            process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            return process
        except:
            return None
    
    def start_apocalypse(self, count=50):
        print(f"[*] Starting WiFi Apocalypse with {count} fake networks...")
        
        if not self.create_monitor_mode():
            print("[-] Failed to create monitor mode")
            return
        
        self.running = True
        processes = []
        
        for i in range(count):
            template = random.choice(self.ssid_templates)
            if "{}" in template:
                ssid = template.format(random.randint(1, 999))
            elif "{:04d}" in template:
                ssid = template.format(random.randint(1, 9999))
            else:
                ssid = template
            
            channel = random.choice([1, 6, 11])
            
            print(f"[{i+1}/{count}] Creating: {ssid} on channel {channel}")
            
            proc = self.create_fake_ap(ssid, channel)
            if proc:
                processes.append(proc)
            
            time.sleep(0.5)
        
        print(f"\n[+] Created {len(processes)} fake networks!")
        print("[*] Press Ctrl+C to stop")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n[*] Stopping WiFi Apocalypse...")
            for proc in processes:
                proc.terminate()
        
        subprocess.run(["sudo", "airmon-ng", "stop", self.interface + "mon"])

if __name__ == "__main__":
    apoc = WiFiApocalypse()
    apoc.start_apocalypse(30)
