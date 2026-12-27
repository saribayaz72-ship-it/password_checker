\# Password Strength Checker



A command-line Python tool that checks password strength, explains why a password is weak, and suggests a stronger alternative.



\## Features

\- Checks 5 strength rules: length, uppercase, lowercase, number, symbol

\- Flags passwords from a list of 100 common weak passwords

\- Scores passwords out of 6 and rates them WEAK / MEDIUM / STRONG

\- Generates a random strong password suggestion when input is weak



\## How to Run

1\. Install Python 3

2\. Open a terminal in this folder

3\. Run: `python password\_checker.py`



\## Sample Output



```text

====================================================

&#x20;  PASSWORD STRENGTH CHECKER

&#x20;  Type 'quit' to exit

====================================================

Enter a password to check: Hello123!



&#x20; Strength : STRONG (5/6)

&#x20; Length   : 9 characters



&#x20; Issues found:

&#x20;   x No symbol



&#x20; Suggestions:

&#x20;   -> Add at least one symbol (!@#$%^\&\*)



&#x20; Try this instead: kP9!mQ2vX8zLrT

