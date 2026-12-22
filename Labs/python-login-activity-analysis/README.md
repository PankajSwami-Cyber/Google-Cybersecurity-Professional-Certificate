# Python Login Activity Analysis

## Project Overview

This project demonstrates how Python can be used to analyze login activity from a cybersecurity perspective.

The exercise uses a list of monthly failed login attempts and Python functions to identify unusual patterns in login activity.

## Objectives

- Use Python's built-in `sorted()` function to organize login data.
- Use `max()` to identify the highest number of failed login attempts.
- Create user-defined functions to analyze login activity.
- Calculate the ratio of current-day logins to average daily logins.
- Use `return` statements to reuse calculated results.
- Implement conditional statements to generate security alerts.

## Dataset

The project uses the following monthly failed login attempt counts:

| Month | Failed attempts |
|---|---:|
| January | 119 |
| February | 101 |
| March | 99 |
| April | 91 |
| May | 92 |
| June | 105 |
| July | 108 |
| August | 85 |
| September | 88 |
| October | 90 |
| November | 264 |
| December | 223 |

## Key Findings

- Highest number of failed login attempts: 264.
- Month with the highest number: November.
- December also shows elevated activity, with 223 failed attempts.
- The increase may warrant further investigation.

## Python Concepts Used

- Lists
- `sorted()`
- `max()`
- User-defined functions
- Function parameters
- Variables
- Arithmetic operations
- `return` statements
- Conditional statements (`if`)

## Login Analysis Example

The function `analyze_logins()` compares the number of current-day logins with the user's average daily logins.

Example:

- Username: ejones
- Current-day logins: 9
- Average daily logins: 3
- Login ratio: 3.0

An alert is generated when the ratio is greater than or equal to 3.

## Tools and Technologies

- Python 3
- Jupyter Notebook
- GitHub

## How to Run

1. Download the `.ipynb` notebook.
2. Open it using Jupyter Notebook, JupyterLab, or Google Colab.
3. Run the cells in sequence.
4. Review the outputs and observations.

## Learning Outcome

This project helped develop foundational Python programming skills and demonstrated how functions and conditional logic can support basic cybersecurity log analysis.

## Disclaimer

This is an educational exercise using sample data. The alert threshold is illustrative and does not independently establish malicious activity.
