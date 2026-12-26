\# Testing and Evaluation Report



\## 1. Introduction



The Security Log Analyzer and Automated Alert System was tested to verify its ability to read CSV security logs, normalize records, detect suspicious activities, generate alerts, and save results.



\## 2. Test Environment



\- Programming Language: Python

\- Test Framework: Python unittest

\- Input Format: CSV

\- Sample Dataset: `data/sample\_logs.csv`

\- Output File: `output/alerts.csv`

\- External Dependencies: None (Python standard library)



\## 3. Automated Testing Results



A total of 13 automated tests were executed successfully.



| Component | Tests Passed |

|---|---:|

| Parser | 4 |

| Normalizer | 3 |

| Detection Rules | 5 |

| Integration | 1 |

| \*\*Total\*\* | \*\*13\*\* |



Test execution command:



`py -m unittest discover -s tests -v`



Result: 13 tests passed successfully.



\## 4. Detection Rule Testing



Four detection rules were tested:



\- R1: Detects three or more failed login attempts by a user.

\- R2: Detects a successful login after repeated failed attempts.

\- R3: Detects privilege-change or account-change events.

\- R4: Detects unusual event volume when a user has five or more events.



All five detection-rule tests passed, including the normal-activity test.



\## 5. Parser Testing



Four parser tests were performed:



\- Valid CSV file.

\- Missing file.

\- Empty CSV file.

\- CSV containing headers only.



All four tests passed.



\## 6. Normalizer Testing



Three normalizer tests were performed:



\- Username lowercase conversion.

\- Privileged value normalization.

\- Invalid record handling.



All three tests passed.



\## 7. Integration Testing



One integration test verified the complete processing pipeline:



CSV input → Parsing → Normalization → Detection → Alert storage.



The integration test passed successfully.



\## 8. Sample Execution Results



The application was executed using:



`py main.py`



Observed results:



\- Total logs read: 6

\- Logs normalized successfully.

\- Total alerts generated: 4

\- Alerts saved to: `output/alerts.csv`



The four generated alerts were R1, R2, R3, and R4.



\## 9. Supporting Evidence Verification



The generated alert CSV was inspected after execution.



Each alert contained:



\- Rule identifier.

\- Severity.

\- Username.

\- Description.

\- Supporting evidence.

\- Alert-generation timestamp.



The evidence field contained the relevant source log records used by the detection rules.



\## 10. Limitations



\- The sample dataset is small and synthetic.

\- Detection thresholds are fixed in the source code.

\- The system does not provide real-time monitoring.

\- Detection is rule-based and does not use machine learning.

\- Precision, recall, F1-score, and false-positive rate have not been established using an independently labelled evaluation dataset.

\- Further testing with larger, independently labelled datasets is required.



\## 11. Conclusion



The application successfully processed the sample security logs, normalized records, detected four types of suspicious activities, generated alerts with supporting evidence, and saved the results in CSV format.



All 13 automated tests passed. The results demonstrate that the implemented prototype performs its intended basic log-analysis and alert-generation functions.

