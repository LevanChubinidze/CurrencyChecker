# Currency Checker
### Video Demo: <https://youtu.be/F9Rc2cSLcxI>
### CS50 Python Final Project

**Author:** Levan Chubinidze\
**GitHub / edX Username:** LevanChubinidze\
**Location:** Madrid, Spain\
**Date:** 2025-11-18

------------------------------------------------------------------------

## Overview

Currency Checker is a command‑line application that retrieves and
displays real‑time foreign exchange information from the **National Bank
of Georgia (NBG)**. The goal of the project is to allow users to enter
any valid 3‑letter ISO currency code, and instantly receive the latest
exchange rate information in a clear, readable format.

The program communicates directly with the NBG Monetary Policy API,
processes the response, validates user input, and organizes the result
into a structured output. Additionally, each successful search is logged
with a timestamp and system username, allowing users to review past
lookups.

This project fulfills the requirements of **CS50's Introduction to
Programming with Python** final project, including the use of modular
code, top‑level functions, error handling, testing with `pytest`, and
external API usage.

------------------------------------------------------------------------

## Features

-   Fetches real-time exchange data from the NBG API\
-   Validates user input for correct 3‑letter currency codes\
-   Searches API data to locate the requested currency\
-   Displays rate, name, quantity, and valid‑from date\
-   Logs all lookups to `history.txt`\
-   Includes full test coverage for core functions using `pytest`\
-   Organized into modular helper files for clarity and maintainability\
-   Handles network or API failures gracefully

------------------------------------------------------------------------

## Project Structure

CurrencyChecker/
│── CurrencyChecker.py
│── test_project.py
│── requirements.txt
│── README.md
│── .gitignore
│── history.txt       ← will be ignored
│
└── helpers/
    ├── api.py
    ├── formatter.py
    ├── input_utils.py
    └── logger.py

------------------------------------------------------------------------

## File‑by‑File Explanation

### **CurrencyChecker.py**

The main entry point of the application. It includes all CS50‑required
top‑level functions:\
- `get_data()` --- retrieves API data.\
- `validate_input()` --- validates user currency code input.\
- `find_currency()` --- searches for a matching currency code inside the
returned API data.\
- `main()` --- coordinates program flow, displays results, and logs
history.

### **helpers/api.py**

Sends a request to the NBG API using `requests`. If the API is
unreachable or returns an error, the program exits cleanly with an
informative message.

### **helpers/input_utils.py**

Validates user input to ensure only 3‑letter alphabetic currency codes
are accepted, transforming them into uppercase format.

### **helpers/formatter.py**

Formats currency data into a readable output, showing the exchange rate,
code, quantity, and date.

### **helpers/logger.py**

Appends every successful lookup to `history.txt`, including timestamp
and system username.

### **test_project.py**

Contains automated tests using `pytest`. It mocks input and API
responses to test input validation, currency searching, and wrapper
functions.

### **requirements.txt**

Lists dependencies:\
- `requests`
- `pytest`

------------------------------------------------------------------------

## How to Run

1.  Install dependencies:
    pip install -r requirements.txt

2.  Run the program:
    python CurrencyChecker.py

3.  Execute tests:
    pytest

------------------------------------------------------------------------

## Design Choices

The project is organized using a modular folder structure to keep the
logic separated and maintainable. Wrapping helper functions inside
`CurrencyChecker.py` ensures testability and aligns with CS50 requirements.
Using the NBG API provides real, constantly‑updated data that makes the
tool practical and realistic.

------------------------------------------------------------------------

## Conclusion

Currency Checker successfully delivers up‑to‑date exchange‑rate
information through a simple and intuitive interface. By combining API
usage, input validation, modular code, logging, and testing, the project
demonstrates strong understanding of Python fundamentals while meeting
all expectations for the CS50 Python final project.
