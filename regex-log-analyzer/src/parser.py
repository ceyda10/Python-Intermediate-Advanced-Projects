import re
from src.patterns import LEVEL_PATTERN, IP_PATTERN


def read_logs(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print("Hata: Log dosyası bulunamadı!")
        return []


def analyze_logs(lines):
    level_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}
    failed_ips = {}

    for line in lines:
        level_match = re.search(LEVEL_PATTERN, line)
        if level_match:
            level = level_match.group().strip("[]")
            level_counts[level] += 1

        if "FAILED LOGIN" in line:
            ip_match = re.search(IP_PATTERN, line)
            if ip_match:
                ip = ip_match.group()
                failed_ips[ip] = failed_ips.get(ip, 0) + 1

    return level_counts, failed_ips