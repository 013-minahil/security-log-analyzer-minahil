\# Testing and Evaluation Report



\## 1. Introduction

This report describes the testing and evaluation of the Security Log Analyzer and Automated Alert System. The purpose of testing is to verify that the system reads, normalizes, analyzes, and stores security log data correctly.



\## 2. Testing Environment

\- Programming Language: Python

\- Test Framework: Python unittest

\- Dependencies: Python standard library only

\- Dataset: Synthetic sample security logs



\## 3. Automated Testing Results

A total of 14 automated tests were executed successfully.



| Component | Tests | Result |

|---|---:|---|

| Parser | 4 | Passed |

| Normalizer | 3 | Passed |

| Detection Rules | 6 | Passed |

| Integration | 1 | Passed |

| Total | 14 | Passed |



Command used:



&#x20;   py -m unittest discover -s tests -v



Final result:



&#x20;   Ran 14 tests

&#x20;   OK



\## 4. Detection Rule Testing



\- R1: Detects three or more failed login attempts by a username.

\- R2: Detects a successful login after at least three previous failed attempts.

\- R3: Detects privilege\_change or account\_change events.

\- R4: Detects five or more total events for a username in the dataset.



All four detection rules were tested successfully.



\## 5. Supporting Evidence Verification

An additional automated test verifies that generated alerts contain a non-empty evidence field. This evidence contains relevant source log information to help explain why an alert was generated.



\## 6. Parser Testing

Four tests verify valid CSV input, missing files, empty CSV files, and CSV files containing headers only.



\## 7. Normalizer Testing

Three tests verify username normalization, privileged account value handling, and invalid record handling.



\## 8. Integration Testing

The integration test verifies the complete processing pipeline:

1\. Read the sample CSV log file.

2\. Normalize the records.

3\. Generate security alerts.

4\. Save alerts to a CSV output file.



The integration test passed successfully.



\## 9. Sample Execution

The sample dataset contains six synthetic log records.



The application generated four alerts and saved them to:



&#x20;   output/alerts.csv



The generated alerts included R1, R2, R3, and R4.



\## 10. Evaluation and Limitations

The automated tests confirm that the implemented functions and processing pipeline work for the tested scenarios.



The project uses a small synthetic dataset. Therefore, precision, recall, F1-score, and false-positive rate are not claimed because an independently labelled evaluation dataset is not available.



Other limitations include:

\- Detection thresholds are fixed in the source code.

\- The system processes CSV files rather than live security events.

\- It does not include machine learning or threat intelligence integration.

\- Results depend on the quality and structure of the input logs.



\## 11. Conclusion

All 14 automated tests passed successfully. The parser, normalizer, four detection rules, supporting evidence, and integrated processing pipeline were tested. The system successfully generated and stored alerts using the provided synthetic dataset.

