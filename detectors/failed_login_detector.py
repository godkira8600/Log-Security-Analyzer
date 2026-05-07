import re
from collections import Counter


def failed_login(logs):
        sus_f=False
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        allips = []
        for line in logs:
            if "Failed login" in line:
                allips.extend(re.findall(ip_pattern, line))
        ip_attempts = Counter(allips)
        print("---------Failed Login Attempts---------\n")
        
        
        # for ip, attempts in ip_attempts.items():
            # if attempts < 3:
                # print(f"[LOW RISK] IP {ip} has {attempts} failed login attempts.")
            # elif attempts >= 3 and attempts < 5:
                # print(f"[MEDIUM RISK] IP {ip} has {attempts} failed login attempts.")
                # sus_f=True
            # else:
                # print(f"[HIGH RISK] IP {ip} has {attempts} failed login attempts.")
                # sus_f=True
        
        # print(f"\nTotal Number Of Attempts : {sum(ip_attempts.values())}")

        # print("\n---------------------------------------")
        return (ip_attempts, sus_f)