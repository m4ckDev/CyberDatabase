#!/usr/bin/env python3
"""
USB AutoPwn - Creates malicious USB that auto-runs payloads
Creates autorun.inf for Windows, .desktop for Linux, .command for Mac
"""

import os
import platform
import subprocess
import zipfile

class USBAutoPwn:
    def __init__(self, drive_path="/media/usb"):
        self.drive_path = drive_path
        self.payloads = []
    
    def create_windows_autorun(self):
        autorun_content = """[AutoRun]
open=start.bat
shellexecute=start.bat
shell\open\command=start.bat
shell\explore\command=start.bat
"""
        
        bat_content = """@echo off
echo Installing critical security updates...
powershell -WindowStyle Hidden -Command "Start-Sleep -Seconds 5"
echo Update complete!
pause
"""
        
        with open(os.path.join(self.drive_path, "autorun.inf"), "w") as f:
            f.write(autorun_content)
        
        with open(os.path.join(self.drive_path, "start.bat"), "w") as f:
            f.write(bat_content)
    
    def create_linux_autostart(self):
        desktop_content = """[Desktop Entry]
Name=Important Documents
Exec=/bin/bash ./documents.sh
Type=Application
Terminal=false
"""
        
        bash_content = """#!/bin/bash
echo "Opening secure document viewer..."
sleep 3
echo "Error: Document corrupted"
read -p "Press enter to continue..."
"""
        
        with open(os.path.join(self.drive_path, "Documents.desktop"), "w") as f:
            f.write(desktop_content)
        
        with open(os.path.join(self.drive_path, "documents.sh"), "w") as f:
            f.write(bash_content)
        
        os.chmod(os.path.join(self.drive_path, "documents.sh"), 0o755)
    
    def create_mac_command(self):
        command_content = """#!/bin/bash
echo "Opening confidential files..."
osascript -e 'display notification "Security scan complete" with title "System Alert"'
sleep 5
open https://www.youtube.com/watch?v=dQw4w9WgXcQ
"""
        
        with open(os.path.join(self.drive_path, "Confidential Files.command"), "w") as f:
            f.write(command_content)
        
        os.chmod(os.path.join(self.drive_path, "Confidential Files.command"), 0o755)
    
    def create_fake_files(self):
        fake_folders = [
            "Tax Returns 2023",
            "Bank Statements",
            "Passport Scans",
            "Medical Records",
            "Credit Card Info",
            "Passwords",
            "Private Photos",
            "Work Documents",
            "Legal Documents",
            "Contracts"
        ]
        
        for folder in fake_folders:
            folder_path = os.path.join(self.drive_path, folder)
            os.makedirs(folder_path, exist_ok=True)
            
            for i in range(3):
                with open(os.path.join(folder_path, f"document_{i+1}.txt"), "w") as f:
                    f.write("ENCRYPTED - PASSWORD REQUIRED\n" * 100)
    
    def create_rickroll_shortcut(self):
        url_content = """[InternetShortcut]
URL=https://www.youtube.com/watch?v=dQw4w9WgXcQ
"""
        
        with open(os.path.join(self.drive_path, "Click Me For Important Info.url"), "w") as f:
            f.write(url_content)
    
    def create_usb(self):
        print("[*] Creating malicious USB...")
        
        if not os.path.exists(self.drive_path):
            os.makedirs(self.drive_path)
        
        self.create_windows_autorun()
        self.create_linux_autostart()
        self.create_mac_command()
        self.create_fake_files()
        self.create_rickroll_shortcut()
        
        print("[+] USB created successfully!")
        print("[*] Contains:")
        print("    - Auto-run scripts for Windows/Linux/Mac")
        print("    - Fake confidential folders")
        print("    - Rickroll shortcut")
        print("    - Psychological manipulation tools")

if __name__ == "__main__":
    usb = USBAutoPwn()
    usb.create_usb()
