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
        return (ip_attempts)