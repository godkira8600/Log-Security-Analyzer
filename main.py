from detectors import failed_login_detector as failed_login
from detectors import unauthorized_access_detector as unauthorized_access
from datetime import datetime

#Output Printing Section
suspicious_found=False
with open('logs/sample_logs-bf.txt', 'r', encoding='utf-8') as z:
        logs = z.readlines()

ip_attempts = failed_login.failed_login(logs)
ip_error = unauthorized_access.unauthorized_access(logs)

print("------------Security Report------------\n")
print("---------Failed Login Attempts---------\n")
for ip, attempts in ip_attempts.items():
            if attempts < 3:
                print(f"[LOW RISK] IP {ip} --> {attempts}")

            elif attempts >= 3 and attempts < 5:
                print(f"[MEDIUM RISK] IP {ip} --> {attempts}")
                suspicious_found=True
            else:
                print(f"[HIGH RISK] IP {ip} --> {attempts}")
                suspicious_found=True
        
print(f"\nTotal Number Of Attempts : {sum(ip_attempts.values())}")

print("\n-----------Unauthorized Access Attempts------------\n")
for ip, attempts in ip_error.items():
    print(f"[CRITICAL] Unauthorized Access From {ip} --> {attempts}")
    suspicious_found=True
print(f"\nTotal Unauthorized Access Attempts : {sum(ip_error.values())}")

if not suspicious_found:
        print("No Suspicious IPs found.")     
print("\n---------------------------------------")

#Security Report In File section

with open('reports/security_report.txt', 'w', encoding='utf-8') as report:
    report.write("---------Security Report---------\n\n")

    report.write(f"Generated on {datetime.now()}\n\n")

    report.write(f"Total Analyzed logs : {len(logs)}")
    report.write(f"\nTotal Failed Login Attempts : {sum(ip_attempts.values())}")
    report.write(f"\nTotal Unauthorized Access Attempts : {sum(ip_error.values())}")

    report.write("\n\n-----------Failed Login---------\n\n")
    for ip, attempts in ip_attempts.items():
            if attempts < 3:
                report.write(f"[LOW RISK] IP {ip} --> {attempts}\n")
            elif attempts >= 3 and attempts < 5:
                report.write(f"[MEDIUM RISK] IP {ip} --> {attempts}\n")
                suspicious_found=True
            else:
                report.write(f"[HIGH RISK] IP {ip} --> {attempts}\n")
                suspicious_found=True
        
    report.write("\n-----------Unauthorized Access------------\n\n")
    for ip, attempts in ip_error.items():
        report.write(f"[CRITICAL] Unauthorized Access From {ip} --> {attempts}\n")
        suspicious_found=True

    if not suspicious_found:
        report.write("No Suspicious IPs found.")     
    report.write("\n---------------------------------------")