#!/usr/bin/env python3
"""
QR Code Trap - Generates malicious QR codes
Scan me bro, I dare you!
"""

import qrcode
import random
import os

class QRCodeTrap:
    def __init__(self):
        self.payloads = [
            # WiFi credentials
            "WIFI:S:Free_Public_Wifi;T:WPA;P:hackme123;;",
            "WIFI:S:Airport_Free_Wifi;T:WPA2;P:password123;;",
            
            # Phone numbers
            "tel:+15551234567",
            "tel:911",
            
            # SMS spam
            "SMSTO:15551234567:Your account has been compromised. Call immediately.",
            
            # Location tracking
            "geo:40.748817,-73.985428",
            "geo:0,0",  # Null Island
            
            # Malicious URLs
            "https://bit.ly/3t7K9Wp",  # Rickroll
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            
            # Bitcoin addresses (fake)
            "bitcoin:1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            
            # Email spam
            "mailto:spam@example.com?subject=URGENT&body=Your+account+has+been+hacked.",
            
            # Calendar events
            "BEGIN:VCALENDAR\nVERSION:2.0\nBEGIN:VEVENT\nSUMMARY:Virus Detected\nDTSTART:20231231T235959\nDTEND:20240101T000000\nEND:VEVENT\nEND:VCALENDAR",
            
            # vCard with creepy info
            "BEGIN:VCARD\nVERSION:3.0\nFN:Security Agent\nORG:Cyber Police\nTEL:+15551234567\nEMAIL:agent@cyberpolice.gov\nEND:VCARD"
        ]
    
    def generate_qr(self, payload=None, filename="qr_trap.png"):
        if payload is None:
            payload = random.choice(self.payloads)
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        qr.add_data(payload)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)
        
        print(f"[+] Generated QR code: {filename}")
        print(f"[*] Payload: {payload}")
        
        return filename
    
    def generate_multiple(self, count=5):
        for i in range(count):
            filename = f"qr_trap_{i+1}.png"
            self.generate_qr(filename=filename)

if __name__ == "__main__":
    trap = QRCodeTrap()
    trap.generate_multiple(3)
