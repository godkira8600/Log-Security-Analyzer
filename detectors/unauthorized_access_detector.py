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
        return (ip_error)