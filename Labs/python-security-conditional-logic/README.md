# Python Security Lab: Conditional Statements

## Project overview

This beginner-friendly Python project applies conditional statements to a simple security-operations scenario. It demonstrates how to check whether an operating system needs an update and how to evaluate login attempts against an approved-user list and organization hours.

## What this project demonstrates

- `if`, `elif`, and `else` statements
- Equality comparisons with `==`
- Membership checks with `in`
- Logical operators: `or` and `and`
- Testing approved and unapproved usernames and in-hours/out-of-hours login attempts

## Repository contents

```text
python-security-conditional-logic/
├── README.md
├── .gitignore
└── notebooks/
    └── python_security_conditional_statements.ipynb
```

## How to run the notebook

### Option 1: Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Choose **File → Upload notebook**.
3. Select `python_security_conditional_statements.ipynb` from the `notebooks` folder.
4. Run the cells from top to bottom.
5. Change the sample `system`, `username`, and `organization_hours` values to test the different outcomes.

### Option 2: Run locally

1. Install Python 3.
2. Install Jupyter: `python -m pip install notebook`.
3. From the project directory, run: `jupyter notebook`.
4. Open the notebook in the `notebooks` folder and run the cells.

## Logic summary

| Check | Condition | Result in this exercise |
|---|---|---|
| OS up to date | `system == "OS 2"` | No update needed |
| OS requires update | `system == "OS 1" or system == "OS 3"` | Update needed |
| User authorization | `username in approved_list` | Access message based on allow-list membership |
| Organization hours | `organization_hours` is `True` | During-hours message |
| Combined login decision | `username in approved_list and organization_hours` | Success only when both conditions are true |

## Key learning

The `and` operator is important in the final login check: both authorization and the time condition must be true to print the success message. The earlier independent checks report authorization and timing separately.

## Scope and safety note

This is a learning exercise, not a production security control. It uses fictional usernames, static values, and printed messages. Real access control must be implemented and enforced by trusted authentication and authorization systems, with reliable time handling and audit logging.

## Credits and academic integrity

This repository contains a personal implementation and summary created while practicing a guided Python conditional-statements lab. Add the course/provider name and your own completion date if appropriate. Do not upload course-provided instructions, screenshots, proprietary datasets, or platform materials unless their license or the provider's rules allow redistribution. Review your course's sharing policy before making coursework public.

## Suggested next improvements

- Refactor repeated login checks into functions.
- Add automated tests for the four combinations of approved/unapproved users and in-hours/out-of-hours attempts.
- Use Python's `datetime` module to evaluate actual timestamps rather than a manually assigned Boolean.
