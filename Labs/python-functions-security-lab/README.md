# Python Functions for Security Automation

A beginner-friendly Python lab demonstrating how functions, `for` loops, lists, and string concatenation can support repetitive cybersecurity tasks.

## Project overview

This project explores two small automation patterns:

1. Define and call an `alert()` function to display a potential security warning.
2. Iterate through a list of approved usernames and combine the usernames into one readable string.

The exercises focus on the fundamentals of writing reusable Python code and formatting data for later use.

## Concepts practiced

- Defining and calling user-defined functions
- Using `for` loops and `range()`
- Iterating over a Python list
- Printing values
- Combining strings with the `+` operator
- Formatting a string with comma-and-space separators
- Using `str.join()` as a concise alternative to manual concatenation

## Files

| File | Description |
|---|---|
| `python_functions_security_lab.ipynb` | Complete Jupyter Notebook with code cells, explanations, and answers to the lab reflection questions |
| `README.md` | Project overview and instructions |
| `.gitignore` | Ignores common temporary Python and Jupyter files |

## Run the notebook

You can view the notebook directly on GitHub. To execute the code:

1. Download `python_functions_security_lab.ipynb` from this repository.
2. Open it in Jupyter Notebook/JupyterLab, or upload it to Google Colab.
3. Run the cells from top to bottom.

The examples use only Python's standard features; no external packages are required.

## Example output

The final `list_to_string()` exercise produces a comma-separated string similar to:

```text
elarson, bmoreno, tshah, sgilmore, eraab, gesparza, alevitsk, wjaffrey,
```

The trailing comma and space are intentional in the exercise because a separator is appended during every loop iteration. The notebook also demonstrates `", ".join(username_list)` as an alternative that avoids a trailing separator.

## Notes and attribution

The usernames are illustrative training data, not real account credentials. Do not publish actual employee usernames, account details, passwords, tokens, logs, or other confidential information in a public repository.

If this work is based on a course or guided lab, add the course/provider name and link here, and follow the course's rules for sharing graded or proprietary materials. This repository summarizes the learning exercise rather than reproducing the full assignment instructions.

## Learning outcome

After completing the exercises, a learner should be able to define and call simple functions, repeat operations with loops, process list elements, and build a readable string from multiple values.
