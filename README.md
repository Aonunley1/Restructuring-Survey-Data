# Team Contribution Survey Restructurer

A Python utility that reshapes peer review survey data exported from Google Forms (or similar tools) into a clean, analysis-ready format.

## What It Does

Survey exports typically store each respondent's ratings for multiple team members across a single wide row. This script **unpivots** that structure so that each row represents one reviewer's evaluation of one team member — making the data far easier to filter, sort, and analyze.

**Before (wide format):**
| Reviewer | Member 1 Name | Member 1 Score | Member 2 Name | Member 2 Score | ... |
|----------|---------------|----------------|---------------|----------------|-----|
| Alice     | Bob           | 4              | Carol         | 5              | ... |

**After (long format):**
| Reviewer | Member Name | Score | ... |
|----------|-------------|-------|-----|
| Alice    | Bob         | 4     | ... |
| Alice    | Carol       | 5     | ... |

## Requirements

- Python 3.7+
- `pandas`
- `tkinter` (included with most Python installations)
- `openpyxl` (for Excel support)

Install dependencies:
```bash
pip install pandas openpyxl
```

## Usage

Run the script directly:
```bash
python "Restructuring CSV file.py"
```

Two file dialogs will appear:

1. **Select Input File** — choose your raw survey export (`.csv`, `.xlsx`, or `.xls`)
2. **Save Output As** — choose where to save the restructured file (`.csv` or `.xlsx`)

The script will print a confirmation message when complete.

## Input File Format

The script expects the following column structure:

| Columns | Description |
|---------|-------------|
| 1 – 4   | `Timestamp`, `Email Address`, `Reviewers Name`, `Team/Group Name` |
| 5+      | Repeating groups of **7 columns** per team member (see below) |

Each group of 7 columns represents one team member being reviewed:

| # | Column Name |
|---|-------------|
| 1 | Member Name |
| 2 | Peer Contribution |
| 3 | Technical Contribution |
| 4 | Ownership and Initiative |
| 5 | Communication |
| 6 | Reliability Under Pressure |
| 7 | General Comments |

> **Note:** The number of team members per group is not fixed — the script processes as many 7-column blocks as exist in the file.

## Output

A reshaped file where every row is a single reviewer → team member pairing. Rows where the **Member Name** is blank, `NA`, `N/A`, `None`, or `Null` are automatically excluded.

Default output filename: `Reshaped_Team_Reviews_Final.csv`

## Notes

- The script saves as `.csv` regardless of the chosen extension in the dialog — rename to `.xlsx` and re-open in Excel if needed, or adjust `final_df.to_csv(...)` to `final_df.to_excel(...)` for native Excel output.
- The input file is never modified.
