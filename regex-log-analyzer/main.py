import json
from src.parser import read_logs, analyze_logs
from src.anonymizer import anonymize_logs
def save_cleaned_logs(output_path, cleaned_lines):
    with open(output_path, "w", encoding="utf-8") as file:
        file.writelines(cleaned_lines)
def save_json_report(json_path, level_counts, failed_ips):
    report_data = {
        "log_levels": level_counts,
        "suspicious_ips": failed_ips
    }
    with open(json_path, "w", encoding="utf-8") as file:
       json.dump(report_data, file, ensure_ascii=False, indent=4)  
def main():
    input_file = "data/sample_server.log"
    output_file = "data/cleaned_report.txt"
    json_output_file = "data/analysis_report.json"
    lines = read_logs(input_file)
    if not lines:
        return 
    level_counts, failed_ips = analyze_logs(lines)
    print("=== LOG LEVEL SUMMARY ===")
    for level, count in level_counts.items():
        print(f"{level}: {count}")
    print("\n=== SUSPICIOUS IP ADDRESS ===")
    for ip, count in failed_ips.items():
        print(f"{ip} -> {count} failed attempts")
    cleaned_lines = anonymize_logs(lines)
    save_cleaned_logs(output_file, cleaned_lines)
    print("\nCleaned report saved succesfully.")
    save_json_report(json_output_file, level_counts, failed_ips)
    print("JSON analysis report saved successfully.")
if __name__ == "__main__":
    main()
