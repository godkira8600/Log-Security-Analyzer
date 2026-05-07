import re
from collections import Counter


def sus_ip():
    with open('logs/sample_logs-m.txt', 'r', encoding='utf-8') as f:
        logs = f.readlines()
        sus_f=False
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        allips = []
        for line in logs:
            if "Failed login" in line:
                allips.extend(re.findall(ip_pattern, line))
        ip_attempts = Counter(allips)
        print("---------Failed Login Attempts---------\n")
        
        print(f"Total Number Of Attempts : {sum(ip_attempts.values())}")
        print("\n")
        for ip, attempts in ip_attempts.items():
            if attempts < 3:
                print(f"[LOW RISK]IP {ip} has {attempts} failed login attempts.")
                sus_f=True
            if attempts >= 3 and attempts < 5:
                print(f"[MEDIUM RISK]IP {ip} has {attempts} failed login attempts.")
                sus_f=True
            if attempts >= 5:
                print(f"[HIGH RISK]IP {ip} has {attempts} failed login attempts.")
                sus_f=True
        

        allunips = []
        for line in logs:
            if "ERROR Unauthorized access attempt" in line:
                allunips.extend(re.findall(ip_pattern, line))
        ip_error = Counter(allunips)
        print("\nUnauthorized Access Attempts:\n")
        for ip, attempts in ip_error.items():
            print(f"{ip}")
            sus_f=True
        

        if not sus_f:
            print("No Suspicious IPs found.")
        print("\n---------------------------------------")
sus_ip()