from detectors import failed_login_detector as f
from detectors import unauthorized_access_detector as u
from datetime import datetime

sus_f=False
with open('logs/sample_logs-m.txt', 'r', encoding='utf-8') as z:
        logs = z.readlines()

ip_attempts = f.failed_login(logs)
ip_error = u.unauthorized_access(logs)

print("------------Security Report------------\n")
print("---------Failed Login Attempts---------\n")
for ip, attempts in ip_attempts.items():
            if attempts < 3:
                print(f"[LOW RISK] IP {ip} has {attempts} failed login attempts.")

            elif attempts >= 3 and attempts < 5:
                print(f"[MEDIUM RISK] IP {ip} has {attempts} failed login attempts.")
                sus_f=True
            else:
                print(f"[HIGH RISK] IP {ip} has {attempts} failed login attempts.")
                sus_f=True
        
print(f"\nTotal Number Of Attempts : {sum(ip_attempts.values())}")

print("\n-----------Unauthorized Access Attempts------------\n")
for ip, attempts in ip_error.items():
    print(f"[CRITICAL] Unauthorized Access From {ip} --> {attempts}")
    sus_f=True
print(f"\nTotal number of unauthorized access attempts : {sum(ip_error.values())}")

if not sus_f:
        print("No Suspicious IPs found.")     
print("\n---------------------------------------")

#Report section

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
                sus_f=True
            else:
                report.write(f"[HIGH RISK] IP {ip} --> {attempts}\n")
                sus_f=True
        
    report.write("\n-----------Unauthorized Access------------\n\n")
    for ip, attempts in ip_error.items():
        report.write(f"[CRITICAL] Unauthorized Access From {ip} --> {attempts}\n")
        sus_f=True

    if not sus_f:
        report.write("No Suspicious IPs found.")     
    report.write("\n---------------------------------------")