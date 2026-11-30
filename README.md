# Personal Expense Tracker with CSV

**Project 03 – Python Programming 

## About
A beginner-friendly command-line application for recording daily expenses. It saves data persistently in a CSV file, so expenses remain available after closing and restarting the program.

## Features
- Add expenses with date, category, description and amount.
- View all saved expenses in a formatted table.
- Filter expenses by category or month (`YYYY-MM`).
- View totals for each category, the grand total and the biggest single expense.
- Validate dates (`YYYY-MM-DD`) and positive numeric amounts.
- Automatically create `expenses.csv` with the required header if it is missing.

## Requirements
- Python 3.10 or newer
- Visual Studio Code (recommended)
- No third-party packages are required. The project uses Python's built-in `csv`, `datetime`, `pathlib` and `collections` modules.

## Run in Visual Studio Code
1. Extract the ZIP file.
2. Open the extracted `personal_expense_tracker` folder in VS Code.
3. Open `main.py`.
4. Open **Terminal → New Terminal**.
5. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use:

   ```bash
   py main.py
   ```

6. Choose an option from the menu by entering a number from 1 to 5.

## CSV file
The program creates `expenses.csv` automatically in the project folder. Its columns are:

```csv
date,category,description,amount
2026-10-04,Food,Lunch,120.50
```

Amounts are stored as text in the CSV and converted to numbers when calculating totals. You can open the CSV file in Excel, LibreOffice Calc or Google Sheets.

## Menu
| Option | Action |
|---|---|
| 1 | Add Expense |
| 2 | View All Expenses |
| 3 | Filter by category or month |
| 4 | Show category totals, grand total and biggest expense |
| 5 | Quit |

## Sample data
The included `expenses.csv` contains 12 fictional sample expenses across October and November 2026. These are made-up examples only; no real bank or personal financial details are used. You can add, edit or delete rows as needed.

## Testing performed
The program was syntax-checked and its menu, CSV persistence, category/month filtering and summary calculations were tested using a temporary test copy of the CSV data.

## Problem fixed
**Problem:** The CSV file may not exist when the program is started for the first time.

**Solution:** The `ensure_file()` function checks whether `expenses.csv` exists and creates it with the required header row when it is missing. This prevents a file-not-found error and allows the program to save expenses from the first run.

## Project structure
```text
personal_expense_tracker/
├── main.py
├── expenses.csv
├── README.md
└── .gitignore
```
