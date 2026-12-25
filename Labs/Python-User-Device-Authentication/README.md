# Python User and Device Authentication System

## Project Overview

This project demonstrates a Python-based user authentication and device verification algorithm developed as part of a cybersecurity learning lab.

The algorithm checks whether a username is approved to access a system and verifies whether the device ID matches the device assigned to that user.

## Objectives

- Manage approved users and devices using Python lists.
- Use `.append()` to add new users and devices.
- Use `.remove()` to remove users and devices.
- Verify user authorization using conditional statements.
- Use `.index()` to identify the position of a username.
- Match users with their assigned devices.
- Develop a login function using conditional logic.

## Technologies Used

- Python 3
- Jupyter Notebook
- GitHub

## Python Concepts Practiced

- Lists
- List indexing
- `.append()` method
- `.remove()` method
- `.index()` method
- Conditional statements (`if`, `elif`, `else`)
- Logical operators (`and`)
- Functions
- User and device verification

## How It Works

1. The system maintains a list of approved usernames.
2. Each username has a corresponding device ID.
3. The system checks whether the username is approved.
4. It retrieves the username's index.
5. It compares the entered device ID with the assigned device ID.
6. It displays an appropriate authentication message.

## Example Output

**Valid username and device:**

```text
The user sgilmore is approved to access the system.
4n482ts is the assigned device for sgilmore
```

**Valid username, incorrect device:**

```text
The user sgilmore is approved to access the system.
wrong123 is not their assigned device.
```

**Unapproved username:**

```text
The username unknown_user is not approved to access the system.
```

## Project Structure

```text
Python-User-Device-Authentication/
│
├── user_device_authentication.ipynb
├── login_system.py
├── README.md
└── .gitignore
```

## Learning Outcomes

Through this project, I practiced developing a basic authentication algorithm, managing user access lists, matching users with assigned devices, and applying Python programming concepts to a cybersecurity scenario.

## Disclaimer

This is an educational demonstration using sample usernames and device IDs. It is not a production-ready authentication system.

## Author

Cybersecurity and Python Learning Portfolio

