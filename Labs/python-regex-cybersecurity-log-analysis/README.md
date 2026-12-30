# Python Regular Expressions for Cybersecurity Log Analysis

## Overview
This project demonstrates how Python regular expressions
can be used in cybersecurity log analysis.

The notebook extracts device IDs based on a specific
pattern, identifies IPv4-formatted addresses from sample
login logs, and compares extracted addresses with a list
of previously flagged IP addresses.

## Objectives
- Identify device IDs starting with r15.
- Extract IP addresses from security logs.
- Understand regular expression patterns.
- Compare IP addresses against a flagged list.
- Automate basic security log analysis.

## Tools and Technologies
- Python
- Jupyter Notebook
- Regular Expressions (re module)

## Key Concepts
- \w and \d
- findall()
- Quantifiers (+ and {1,3})
- String matching
- For loops
- Conditional statements

## Project Workflow
1. Import the re module.
2. Identify target device IDs.
3. Extract IP addresses from sample logs.
4. Refine regex patterns.
5. Compare addresses with flagged addresses.
6. Display investigation results.

## How to Run
1. Download the repository.
2. Open regex_log_analysis.ipynb.
3. Run the cells sequentially.

## Learning Outcomes
Practiced Python automation, pattern matching,
basic security log analysis, and IP address extraction.

## Disclaimer
This project uses educational sample data only.
It is not a production-grade intrusion detection system.
