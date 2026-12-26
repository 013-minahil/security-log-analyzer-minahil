\# Testing and Evaluation Results



\## 1. Testing Overview



The Security Log Analyzer was tested using synthetic security log records. Unit tests and an integration test were executed using Python's unittest framework.



\## 2. Test Results



A total of 13 automated tests were executed.



| Test Category | Tests Passed |

|---|---:|

| Parser Tests | 4 |

| Normalizer Tests | 3 |

| Detection Rule Tests | 5 |

| Integration Tests | 1 |

| Total | 13 |



Overall result: 13 tests passed, 0 failed.



\## 3. Detection Rule Testing



The system includes four detection rules:



\- R1: Repeated failed login attempts.

\- R2: Successful login after repeated failures.

\- R3: Privileged account changes.

\- R4: Unusual event volume.



Positive test cases verify that suspicious activity generates alerts. Negative test cases verify that normal activity does not generate an alert.



\## 4. Parser Testing



The parser was tested for:

\- Valid CSV input.

\- Missing input file.

\- Empty CSV file.

\- CSV containing headers but no records.



All four parser tests passed.



\## 5. Integration Testing



The integration test verified the complete processing pipeline:



1\. Read security logs.

2\. Normalize log records.

3\. Apply detection rules.

4\. Generate alerts.

5\. Save alerts to a CSV output file.



The integration test passed successfully.



\## 6. Sample Execution



The sample dataset contained six synthetic log records.



The application generated four alerts:

\- R1: High severity.

\- R2: Critical severity.

\- R3: High severity.

\- R4: Medium severity.



The alerts were saved to output/alerts.csv.



\## 7. Evaluation Limitations



The current evaluation uses a small synthetic dataset. It demonstrates the designed detection scenarios but does not establish real-world detection accuracy.



Precision, recall, F1-score and false-positive rate require a larger independently labelled dataset. These metrics are therefore not claimed as validated performance results.



Processing time and detection performance should be evaluated further using larger datasets.



\## 8. Conclusion



All 13 automated tests passed successfully. The application successfully processed the sample logs, generated alerts and saved the results. Further evaluation with larger and realistic datasets is recommended.

