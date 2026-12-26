\# System Architecture and Design



\## 1. System Overview



The Security Log Analyzer and Automated Alert System is a Python-based application designed to process security log records and identify suspicious activity using predefined detection rules.



\## 2. System Architecture



The system follows a modular architecture consisting of the following components:



1\. Input Dataset: Provides security log records in CSV format.

2\. Parser: Reads CSV records using Python's CSV module.

3\. Normalizer: Standardizes usernames, timestamps, event types, statuses and privileged indicators.

4\. Detection Engine: Applies four predefined security detection rules.

5\. Alert Generator: Adds timestamps to generated alerts.

6\. Storage Module: Saves generated alerts into a CSV output file.



\## 3. Processing Workflow



Input CSV

&#x20;  |

&#x20;  v

Parser

&#x20;  |

&#x20;  v

Normalizer

&#x20;  |

&#x20;  v

Detection Engine

&#x20;  |

&#x20;  v

Alert Generator

&#x20;  |

&#x20;  v

CSV Alert Storage



\## 4. Detection Rules



\### R1: Repeated Failed Logins

Detects three or more failed attempts associated with a username.

Severity: High.



\### R2: Successful Login After Repeated Failures

Detects a successful event after at least three failed attempts for the same username.

Severity: Critical.



\### R3: Privileged Account Changes

Detects events with event types privilege\_change or account\_change.

Severity: High.



\### R4: Unusual Event Volume

Detects usernames associated with five or more records in the processed dataset.

Severity: Medium.



\## 5. Technologies Used



\- Python

\- CSV module

\- pathlib

\- unittest

\- Git and GitHub

\- Visual Studio Code or another Python editor



\## 6. Input and Output



Input:

data/sample\_logs.csv



Output:

output/alerts.csv



The output includes the detection rule, severity, username, description and alert timestamp.



\## 7. Design Limitations



The current prototype processes CSV input and uses fixed thresholds. It does not provide real-time monitoring, a graphical dashboard, external threat intelligence or advanced machine-learning detection.



The current detection rules are intended for educational demonstration and require further validation before production use.

