import re
from collections import Counter


def unauthorized_access(logs):
        sus_f=False
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        allunips = []
        for line in logs:
            if "ERROR Unauthorized access attempt" in line:
                allunips.extend(re.findall(ip_pattern, line))
        ip_error = Counter(allunips)
        # print("\n-----------Unauthorized Access Attempts------------\n")
        # for ip, attempts in ip_error.items():
            # print(f"{ip}")
            # sus_f=True
        # print(f"\nTotal number of unauthorized access attempts : {sum(ip_error.values())}")

        # if not sus_f:
            # print("No Suspicious IPs found.")
        # print("\n---------------------------------------")
        return (ip_error, sus_f)