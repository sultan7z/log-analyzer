# Log Analyzer

Automated log analysis tool for detecting errors, patterns, and generating reports.

## Features

- Parse log files automatically
- Detect errors and warnings
- Count log levels (INFO, ERROR, WARNING)
- Identify most common errors
- Generate detailed reports
- Alert on high error rates

## Requirements

- Python 3.x
- No external libraries needed (uses standard library)

## Installation
```bash
git clone https://github.com/sultan7z/log-analyzer.git
cd log-analyzer
```

## Usage
```bash
python3 analyzer.py
```

Reports are saved in `reports/` directory.

## Log Format

The tool expects logs in this format:
```
[YYYY-MM-DD HH:MM:SS] LEVEL: Message
```

Example:
```
[2025-10-24 10:00:00] INFO: Application started
[2025-10-24 10:01:30] ERROR: Database connection failed
[2025-10-24 10:02:45] WARNING: High memory usage
```

## Sample Output
```
==================================================
  Log Analyzer Report
==================================================

Total Logs: 15

Log Levels:
- INFO:     6 (40%)
- ERROR:    6 (40%)
- WARNING:  3 (20%)

Top Errors:
1. Failed to connect to API endpoint (3 times)
2. Database query timeout (3 times)

⚠️  WARNING: High error rate detected!
==================================================
```

## Project Structure
```
log-analyzer/
├── analyzer.py       # Main analysis script
├── sample_logs/      # Sample log files
│   └── app.log
├── reports/          # Generated reports
└── README.md
```

## Use Cases

- System monitoring
- Application debugging
- Error tracking
- Performance analysis
- Security auditing

## Author

Sultan

## License

MIT
