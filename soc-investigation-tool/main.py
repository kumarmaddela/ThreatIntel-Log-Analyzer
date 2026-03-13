from log_parser import extract_ips
from ip_reputation import check_ip

log_file = "logs/sample_logs.txt"

ips = extract_ips(log_file)

report_path = "reports/investigation_report.txt"

print("\n===== SOC Investigation Report =====")

with open(report_path, "w") as report:

    report.write("===== SOC Investigation Report =====\n")

    for ip in ips:

        result = check_ip(ip)

        score = result["abuseConfidenceScore"]
        country = result["countryCode"]

        if score >= 80:
            threat = "HIGH"
            action = "BLOCK IP"
        elif score >= 40:
            threat = "MEDIUM"
            action = "MONITOR"
        else:
            threat = "LOW"
            action = "ALLOW"

        output = f"""
IP: {ip}
Country: {country}
Abuse Score: {score}
Threat Level: {threat}
Recommended Action: {action}
"""

        print(output)
        report.write(output)