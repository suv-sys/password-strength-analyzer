# Password Strength Analyzer

A Python-based Password Strength Analyzer that evaluates password strength using length, character variety, and predictable-pattern checks. It provides both a command-line interface and a dark-themed graphical user interface built with Tkinter.

## Features

- Checks password length.
- Checks for uppercase and lowercase letters.
- Checks for numbers and special characters.
- Identifies passwords from a small common-password list.
- Detects repeated-character and predictable sequential patterns.
- Assigns a password strength rating: Weak, Medium, or Strong.
- Provides suggestions to improve password strength.
- Displays a visual score and requirement checklist in the GUI.
- Includes automated unit tests.

## Technologies Used

- Python 3
- Tkinter
- Regular Expressions (`re`)
- Unittest

## Project Structure

```text
password-strength-analyzer/
├── password_analyzer.py
├── password_gui.py
├── common_passwords.txt
├── test_password_analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/suv-sys/password-strength-analyzer.git
```

### 2. Open the project folder

```bash
cd password-strength-analyzer
```

### 3. Run the command-line version

```bash
python password_analyzer.py
```

### 4. Run the graphical version

```bash
python password_gui.py
```

## Run Automated Tests

Run the following command from the project folder:

```bash
python -m unittest -v
```

## Password Evaluation

The analyzer checks six basic requirements:

1. At least 8 characters.
2. Recommended length of 12 or more characters.
3. At least one uppercase letter.
4. At least one lowercase letter.
5. At least one number.
6. At least one special character.

It also applies additional checks for common passwords, repeated characters, and predictable sequences.

## Password Strength Ratings

- **Weak:** The password has insufficient strength or contains risky patterns.
- **Medium:** The password meets some requirements but may still contain predictable patterns.
- **Strong:** The password meets the implemented checks without detected predictable patterns.

The score is based on six basic requirements. Additional security checks can affect the final rating.

## Screenshots

Screenshots of the application can be found in the `screenshots/` folder.

## Security and Limitations

- Password analysis is performed locally by the application.
- Passwords are not sent to an external server or saved by the application.
- The included common-password file is a small demonstration list, not a complete database of breached passwords.
- This project provides a basic educational assessment, not a guarantee that a password is secure against every attack.

## Author

Created as a Cybersecurity Internship Project.