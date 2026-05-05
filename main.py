import re
from collections import Counter


def sus_ip():
    with open('logs/sample_logs.txt', 'r', encoding='utf-8') as f:
        logs = f.readlines()
        sus_f=False
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        allips = []
        for line in logs:
            if "Failed login" in line:
                allips.extend(re.findall(ip_pattern, line))
        ip_attempts = Counter(allips)
        print("---------Failed Login Attempts---------\n")
        for ip, attempts in ip_attempts.items():
            if attempts > 3:
                print(f"IP {ip} has {attempts} failed login attempts.")
                sus_f=True
        if not sus_f:
            print("No Suspicious IPs found.")
        print("\n---------------------------------------")
sus_ip()