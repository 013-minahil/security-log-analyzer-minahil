\# Security Log Analyzer and Automated Alert System



\## Project Overview

A Python-based security monitoring system that analyzes security logs, identifies suspicious activities, and generates automated alerts.



\## Main Features

\- Reads security logs from CSV files.

\- Parses and normalizes log records.

\- Detects repeated failed login attempts (R1).

\- Detects successful login after repeated failures (R2).

\- Detects privileged account changes (R3).

\- Detects unusual event volume (R4).

\- Generates alerts with severity and timestamps.

\- Saves generated alerts in a CSV file.



\## Technologies Used

\- Python

\- CSV

\- Git and GitHub

\- Python Unittest



\## Project Structure

\- `main.py` — Main application

\- `src/parser.py` — Reads log files

\- `src/normalizer.py` — Normalizes log records

\- `src/rules.py` — Detection rules

\- `src/alerts.py` — Generates alerts

\- `src/storage.py` — Saves alerts

\- `data/` — Sample security logs

\- `output/` — Generated alerts

\- `tests/` — Unit tests



\## How to Run

1\. Install Python 3.

2\. Open the project folder in terminal.

3\. Run:



&#x20;  `py main.py`



\## How to Run Tests



&#x20;  `py -m unittest discover -s tests -v`



\## Testing Status

All 13 automated tests passed successfully (4 parser, 3 normalizer, 5 detection rules, and 1 integration test).


\## Contributors

\- Minahil Nasir

\- Mehak





