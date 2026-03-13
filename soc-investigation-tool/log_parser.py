import re

def extract_ips(log_file):

    ip_pattern = r'\d+\.\d+\.\d+\.\d+'
    ips = []

    with open(log_file, 'r') as file:
        for line in file:
            matches = re.findall(ip_pattern, line)
            for ip in matches:
                ips.append(ip)

    return ips