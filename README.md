# Day 32: Data Acquisition and Cleaning

Phase II · Track B: Data Analyst · Week 7 · Day 32 of 40

## What I Built
Cleaned Otieno Wholesale order data (Aug-Sep 2026) from a messy Excel file to analysis-ready data, with every decision logged.

## Files
- `make_practice_data.py` - Generates the practice Excel file with realistic client problems
- `clean.py` - Audit + cleaning pipeline + validation
- `data/clean/orders_clean.csv` - Clean data, 174 rows
- `data/clean/cleaning_log.csv` - Every cleaning decision and row counts
- `data_quality_note.md` - One-page note: can the client trust these numbers?
- `data/raw/` - Original file, never edited, not pushed to GitHub

## Audit Findings
Blank rows: 5 | Duplicates: 6 | Missing county: 4
County spellings: 17 | Price as text: 63 | Returns: 3

## Validated Totals
Orders: 174 | Customers: 29 | Net revenue: KES 9,294,500

## How To Run
```bash
pip install pandas openpyxl
python make_practice_data.py
python clean.py


## Week 7 Complete (Day 31-35)
Day 31 Scoping | Day 32 Cleaning | Day 33 Analysis | Day 34 Report & Deck | Day 35 Delivery
Final deliverables in delivery_otieno/ folder.