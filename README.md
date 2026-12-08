
# Personal Expense Tracker with CSV

## Project Description
A simple Python-based Personal Expense Tracker that helps users record, view, and manage daily expenses. All expense records are stored permanently in a CSV file.

## Features
- Add daily expenses
- View all expenses
- Filter expenses by category
- Category-wise expense summary
- CSV file read and write operations
- Date and amount validation
- Persistent data storage

## Technologies Used
- Python
- CSV Module
- OS Module
- Datetime Module

## Project Files
- expense_tracker.py - Main Python program
- expenses.csv - Expense records
- README.md - Project documentation

## How to Run
1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

py expense_tracker.py

## Sample Categories
- Food
- Travel
- Education
- Shopping

## Problem Fixed
Initially, categories with uppercase and lowercase letters were treated as separate categories. I fixed this by using the title() method to standardize category names before calculating the summary.

## Conclusion
This project helped me understand Python CSV file handling, data storage, filtering, input validation, and category-wise summary calculations.
