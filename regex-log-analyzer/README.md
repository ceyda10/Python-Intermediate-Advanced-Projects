# RegEx Log Analyzer

A Python script that parses server log files using regular expressions, counts log levels, flags IP addresses with failed login attempts, and masks email addresses and phone numbers.

## Project Structure

```text
regex-log-analyzer/
├── data/
│   ├── sample_server.log
│   └── cleaned_report.txt
├── src/
│   ├── __init__.py
│   ├── patterns.py
│   ├── parser.py
│   └── anonymizer.py
├── main.py
└── README.md