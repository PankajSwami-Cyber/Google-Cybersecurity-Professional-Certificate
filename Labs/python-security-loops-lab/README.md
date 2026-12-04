# Python Security Loops Lab

A beginner-friendly Python project demonstrating iterative statements in a cybersecurity scenario. The exercises automate repeated network-connection messages, inspect login IP addresses against an allow list, and generate sequential Sales employee IDs.

## Learning objectives

- Use `for` loops with `range()` and lists.
- Use a `while` loop with a counter and update the counter to prevent an infinite loop.
- Check whether an IP address is present in an allow list using `if` and `in`.
- Stop an investigation loop with `break` when an unapproved IP address is encountered.
- Generate unique employee IDs in a specified numeric range and show a threshold alert.

## Project files

| File | Purpose |
|---|---|
| `security_loops_lab.py` | Runnable Python script containing all eight tasks. |
| `security_loops_lab.ipynb` | Notebook version with each task, code, and reflection prompts. |

## Requirements

- Python 3.8 or later for the `.py` script.
- Jupyter Notebook, JupyterLab, or Google Colab for the `.ipynb` notebook.
- No third-party Python packages are required.

## Run the project

### Option 1: Run the Python script

```bash
python security_loops_lab.py
```

### Option 2: Run the notebook

Open `security_loops_lab.ipynb` in Jupyter or upload it to Google Colab, then run the cells from top to bottom.

## Task summary

1. Print a connection-failure message three times with `for` and `range(3)`.
2. Use a configurable `connection_attempts` variable with `range(connection_attempts)`.
3. Repeat the message with `while connection_attempts < 3`, incrementing the counter each iteration.
4. Display each IP address in the login-attempt list.
5. Compare every attempted IP address with `allow_list` and report whether it is allowed.
6. Use `break` to stop at the first IP address that is not in the allow list.
7. Generate IDs from `5000` through `5150`, in increments of `5`.
8. Display `Only 10 valid employee ids remaining` when the current ID reaches `5100`.

## Key observations and reflection answers

### Question 1: `for` loop versus `while` loop

A `for` loop is convenient when iterating over a known sequence or a fixed number of repetitions. A `while` loop continues as long as its condition is true. With a `while` loop, the programmer must update the counter or change the condition so the loop eventually stops; otherwise, it can become an infinite loop.

### Question 2: Why is `print(i)` before the conditional?

`print(i)` is before the `if` statement so every generated employee ID is displayed. The conditional only checks whether the current ID has reached `5100` and prints the alert at that point. If `print(i)` were inside the conditional, only IDs meeting the condition would be displayed.

### Lab takeaways

Loops reduce repetitive code. `for` loops work well when the number of iterations or items is known, while `while` loops are useful when repetition depends on a condition. Combining loops with membership checks, conditionals, and `break` can support basic security-log review workflows. A counter in a `while` loop must be updated carefully to guarantee termination.

## Example result to notice

In Task 6, the first attempted address (`192.168.142.245`) is not in the sample allow list. The loop therefore prints the investigation warning and stops immediately. Later addresses in the list are not checked in that task. Task 5 is the version that checks every address.

## Security and attribution note

This is an educational, local-only exercise using sample private-network IP addresses. It does not connect to a network, authenticate users, or perform live security monitoring. Before publishing, make sure your repository contains only your own work and permitted course materials. Do not upload credentials, API keys, private logs, personal information, or proprietary lab instructions. If this exercise was completed as part of a course, credit the course/provider accurately and follow its sharing rules.

## Suggested GitHub repository description

`Python practice lab on for/while loops, allow-list IP checks, break statements, and employee ID generation in a cybersecurity scenario.`

## Suggested topics

`python` `cybersecurity` `loops` `for-loop` `while-loop` `security-automation` `beginner-project`
