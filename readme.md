Static Code Analysis – Lab 5 Submission

This repository contains all the files required for Lab 5 on Static Code Analysis.

Files included:

1. inventory_system.py – original given file
2. clean_inventory_system.py – cleaned and updated version
3. pylint_report.txt – report generated using pylint
4. bandit_report.txt – report generated using bandit
5. flake8_report.txt – report generated using flake8
6. README.md – contains issue table and reflection answers

---

Known Issue Table

| Issue                           | Type        | Line(s)    | Description                                             | Fix Approach                                                     |
| ------------------------------- | ----------- | ---------- | ------------------------------------------------------- | ---------------------------------------------------------------- |
| Bare except                     | Code Smell  | 19         | Uses bare except which hides real exceptions            | Replaced with specific exception type and custom error message   |
| Use of eval                     | Security    | 59         | Use of eval can execute arbitrary code                  | Removed eval and used safe logic for input handling              |
| Mutable default argument        | Bug         | 12         | logs=[] shared across function calls                    | Changed default to None and initialized list inside the method   |
| No input validation             | Bug         | 10, 25, 40 | Functions allow invalid types and negative quantities   | Added type and range validation and raised InventoryError        |
| Improper file handling          | Bug         | 45, 50     | open() used without context manager and encoding        | Used “with open(..., encoding='utf-8')” for safe file operations |
| Unused or misconfigured logging | Code Smell  | 5          | Logging imported but not configured properly            | Configured logging and replaced print statements with logger     |
| Naming and style issues         | Style       | Multiple   | Function names not in snake_case and missing docstrings | Renamed functions and added docstrings following PEP8            |
| Deprecated utcnow()             | Maintenance | 66, 90     | datetime.utcnow() deprecated in Python 3.12             | Replaced with datetime.now(UTC)                                  |

---

Verification Summary

Pylint score: 9.59 / 10  
Bandit: No security issues found  
Flake8: Only minor line-length warnings (E501)  
All high and medium severity issues were fixed successfully.

---

Reflection Questions and Answers

1. Which issues were the easiest to fix, and which were the hardest?  
   The easiest issues were replacing the mutable default argument and adding proper logging instead of print statements.  
   The hardest ones were removing eval safely and adding input validation because they required changing the function structure and logic.

2. Did the static analysis tools report any false positives?  
   Yes, pylint showed a warning W1203 (use lazy % formatting in logging).  
   This is not a real issue for this small program because f-strings are safe and make logs easier to read.

3. How would you integrate static analysis tools into your actual software development workflow?  
   I would run pylint, flake8, and bandit locally before each commit to check for issues early.  
   In larger projects, I would use GitHub Actions or a CI pipeline that runs these tools automatically on every push or pull request.  
   The pipeline can fail if pylint score drops below a certain value or if bandit finds a high-severity issue.

4. What tangible improvements did you observe in the code quality, readability, or robustness after applying the fixes?  
   The code is now more readable, structured, and secure.  
   It handles invalid inputs and file operations safely.  
   Logging makes debugging easier.  
   The pylint score improved to 9.59, and no security issues were found by bandit.  
   Overall, the code quality and maintainability have improved a lot.

---

Student Details  
Name: Varalakshmi K M  
SRN: PES1UG24AM815  
Course: Software Engineering Lab – Lab 5  
Topic: Static Code Analysis (Pylint, Bandit, Flake8)
