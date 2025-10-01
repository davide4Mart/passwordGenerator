Overview
This project is a simple password generator written in Python.
It creates random, secure passwords while ensuring they contain at least one uppercase letter, lowercase letter, digit, and symbol.

Additionally, the program evaluates the strength of the generated password based on entropy (measured in bits).

Features
Generates a password with customizable length.
Ensures inclusion of:
✅ Uppercase letters
✅ Lowercase letters
✅ Digits
✅ Symbols

Shuffles characters to avoid predictable patterns.
Evaluates password strength using entropy calculation.
User-friendly loop to generate multiple passwords in one run.
Password Strength Evaluation
The password strength is calculated using the formula:

Entropy = log2(N) * L

Where:
L = password length
N = number of possible characters (94 in this case)

Strength Levels:
🔴 Very Weak: < 28 bits
🟠 Weak: 28–35 bits
🟡 Average: 36–59 bits
🟢 Strong: 60–127 bits
🔵 Very Strong: ≥ 128 bits

Example Run
How many characters for your password? 12
Here is your password : 9@aB*dR7pF&z
Your password is strong

Requirements
Python 3.x
(No external libraries required)

Possible Improvements
Add color-coded output for password strength.
Option to let users choose which character sets to include.
GUI version using Tkinter or PyQt.
