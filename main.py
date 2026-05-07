from detectors import failed_login_detector as f
from detectors import unauthorized_access_detector as u

with open('logs/sample_logs-m.txt', 'r', encoding='utf-8') as z:
        logs = z.readlines()

f.failed_login(logs)
u.unauthorized_access(logs)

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
    print(f"{ip}")
    sus_f=True
print(f"\nTotal number of unauthorized access attempts : {sum(ip_error.values())}")

if not sus_f:
        print("No Suspicious IPs found.")     
print("\n---------------------------------------")