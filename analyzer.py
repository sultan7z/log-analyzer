import re
from collections import Counter
from datetime import datetime

def parse_log_line(line):
    pattern = r'\[(.*?)\] (\w+): (.*)'
    match = re.match(pattern, line)
    
    if match:
        timestamp = match.group(1)
        level = match.group(2)
        message = match.group(3)
        return {
            'timestamp': timestamp,
            'level': level,
            'message': message
        }
    return None

def generate_report(logs, output_file):
    total = len(logs)
    
    info_count = sum(1 for log in logs if log['level'] == 'INFO')
    error_count = sum(1 for log in logs if log['level'] == 'ERROR')
    warning_count = sum(1 for log in logs if log['level'] == 'WARNING')
    
    error_messages = [log['message'] for log in logs if log['level'] == 'ERROR']
    error_counter = Counter(error_messages)
    
    warning_messages = [log['message'] for log in logs if log['level'] == 'WARNING']
    warning_counter = Counter(warning_messages)
    
    report = []
    report.append("="*50)
    report.append("  Log Analysis Report")
    report.append("="*50)
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    report.append(f"Total Logs: {total}")
    report.append("")
    
    report.append("Log Levels:")
    report.append(f"- INFO:    {info_count:2d} ({info_count*100//total}%)")
    report.append(f"- ERROR:   {error_count:2d} ({error_count*100//total}%)")
    report.append(f"- WARNING: {warning_count:2d} ({warning_count*100//total}%)")
    report.append("")
    
    report.append("Top Errors:")
    for i, (error, count) in enumerate(error_counter.most_common(5), 1):
        report.append(f"{i}. {error} ({count} times)")
    report.append("")
    
    report.append("Top Warnings:")
    for i, (warning, count) in enumerate(warning_counter.most_common(5), 1):
        report.append(f"{i}. {warning} ({count} times)")
    report.append("")
    
    if error_count > total * 0.3:
        report.append("⚠️  ALERT: High error rate detected!")
        report.append("")
    
    report.append("Recommendations:")
    if "API endpoint" in str(error_messages):
        report.append("- Check API endpoint connectivity")
    if "Database" in str(error_messages):
        report.append("- Review database connection settings")
    if "timeout" in str(error_messages):
        report.append("- Consider increasing timeout values")
    
    report.append("")
    report.append("="*50)
    
    report_text = "\n".join(report)
    
    print(report_text)
    
    with open(output_file, 'w') as f:
        f.write(report_text)
    
    print(f"\nReport saved to: {output_file}")

def analyze_logs(file_path):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: File not found!")
        return
    
    logs = []
    for line in lines:
        parsed = parse_log_line(line)
        if parsed:
            logs.append(parsed)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f"reports/report_{timestamp}.txt"
    
    generate_report(logs, output_file)

def main():
    log_file = "sample_logs/app.log"
    analyze_logs(log_file)

if __name__ == "__main__":
    main()
