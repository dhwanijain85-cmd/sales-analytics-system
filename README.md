# Sales Analytics System

A Python-based sales data analytics system for first-year engineering students.

---

## Quick Start

```bash
# 1. Setup
cd sales-analytics-system
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Run
python3 main.py
```

When prompted, enter `n` to process all data or `y` to apply filters.

---

## Project Structure

```
sales-analytics-system/
├── main.py                    # Run this file
├── requirements.txt           # Dependencies (requests)
├── utils/
│   ├── file_handler.py        # Task 1 & 4 - File operations
│   ├── data_processor.py      # Task 2 - Analysis functions
│   └── api_handler.py         # Task 3 - API integration
├── data/
│   ├── sales_data.txt         # Input file (pipe-delimited)
│   └── enriched_sales_data.txt # Output (after API enrichment)
└── output/
    └── sales_report.txt       # Generated report
```

---

## Input Data Format

Pipe-delimited file with 8 columns:

```
TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region
T001|2024-12-01|P101|Laptop|2|45000|C001|North
T002|2024-12-01|P102|Mouse|5|500|C002|South
```

---

## What the Application Does

When you run `python3 main.py`, it performs these 10 steps:

| Step | Action |
|------|--------|
| 1 | Read sales data from file |
| 2 | Parse and clean data |
| 3 | Show filter options (regions, amount range) |
| 4 | Validate transactions |
| 5 | Analyze sales data |
| 6 | Fetch products from DummyJSON API |
| 7 | Enrich data with API info |
| 8 | Save enriched data |
| 9 | Generate report |
| 10 | Display summary |

---

## Features by Task

### Task 1 - File Handling (`utils/file_handler.py`)

| Function | Purpose |
|----------|---------|
| `read_sales_data(filename)` | Read file with encoding handling |
| `parse_transactions(raw_lines)` | Parse pipe-delimited data to dictionaries |
| `validate_and_filter(transactions, region, min_amount, max_amount)` | Validate and filter data |

### Task 2 - Data Analysis (`utils/data_processor.py`)

| Function | Purpose |
|----------|---------|
| `calculate_total_revenue(transactions)` | Sum of Quantity * UnitPrice |
| `region_wise_sales(transactions)` | Sales breakdown by region |
| `top_selling_products(transactions, n)` | Top n products by quantity |
| `customer_analysis(transactions)` | Customer spending patterns |
| `daily_sales_trend(transactions)` | Revenue by date |
| `find_peak_sales_day(transactions)` | Highest revenue day |
| `low_performing_products(transactions, threshold)` | Products below threshold |

### Task 3 - API Integration (`utils/api_handler.py`)

| Function | Purpose |
|----------|---------|
| `fetch_all_products()` | Get products from DummyJSON API |
| `create_product_mapping(products)` | Create ID to product info mapping |
| `enrich_sales_data(transactions, mapping)` | Add API data to transactions |
| `save_enriched_data(enriched, filename)` | Save enriched data to file |

### Task 4 - Report Generation (`utils/file_handler.py`)

| Function | Purpose |
|----------|---------|
| `generate_sales_report(transactions, enriched, output_file)` | Generate 8-section report |

---

## Validation Rules

| Field | Rule |
|-------|------|
| TransactionID | Must start with 'T' |
| ProductID | Must start with 'P' |
| CustomerID | Must start with 'C' |
| Quantity | Must be > 0 |
| UnitPrice | Must be > 0 |

---

## Sample Output

```
==================================================
         SALES ANALYTICS SYSTEM
==================================================

[1/10] Reading sales data...
    Done! Read 80 records

[2/10] Parsing and cleaning data...
    Done! Parsed 78 records

[3/10] Filter Options Available:
    Regions: East, North, South, West
    Amount Range: Rs.2,500.00 - Rs.165,000.00

    Do you want to filter data? (y/n): n

[4/10] Validating transactions...
    Done! Valid: 73 | Invalid: 5

[5/10] Analyzing sales data...
    Done! Total Revenue: Rs.2,195,500.00

[6/10] Fetching product data from API...
    Done! Fetched 100 products

[7/10] Enriching sales data...
    Done! Enriched 0/73 transactions (0.0%)

[8/10] Saving enriched data...
    Done! Saved to: data/enriched_sales_data.txt

[9/10] Generating report...
    Done! Report saved to: output/sales_report.txt

[10/10] Process Complete!

==================================================
                 SUMMARY
==================================================
  Total Transactions Processed: 73
  Total Revenue: Rs.2,195,500.00
  Report Location: output/sales_report.txt
==================================================
```

---

## Generated Report Sections

The report (`output/sales_report.txt`) contains:

1. **Header** - Title, date, record count
2. **Overall Summary** - Total revenue, transactions, average order value
3. **Region-wise Performance** - Sales by region with percentages
4. **Top 5 Products** - By revenue
5. **Top 5 Customers** - By total spent
6. **Daily Sales Trend** - Date-wise breakdown
7. **Product Performance** - Best day, low performers
8. **API Enrichment Summary** - Match statistics

---

## Testing Individual Functions

```python
# Import functions
from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import calculate_total_revenue, region_wise_sales

# Load data
raw_lines = read_sales_data('data/sales_data.txt')
transactions = parse_transactions(raw_lines)
valid, invalid_count, summary = validate_and_filter(transactions)

# Analyze
print("Total Revenue:", calculate_total_revenue(valid))
print("Regions:", region_wise_sales(valid))
```

---

## Output Files

After running the application, check these files:

| File | Description |
|------|-------------|
| `output/sales_report.txt` | Comprehensive sales report with 8 sections |
| `data/enriched_sales_data.txt` | Sales data with API enrichment fields |

---

## Test Cases

### Test Case 1: Run Without Filters
```bash
python3 main.py
# When prompted: n
```
**Expected:** All 73 valid transactions processed, report generated.

### Test Case 2: Filter by Region
```bash
python3 main.py
# When prompted: y
# Region: North
# Min amount: (press Enter)
# Max amount: (press Enter)
```
**Expected:** Only North region transactions (18 records).

### Test Case 3: Filter by Amount Range
```bash
python3 main.py
# When prompted: y
# Region: (press Enter)
# Min amount: 10000
# Max amount: 100000
```
**Expected:** Transactions between Rs.10,000 and Rs.100,000.

### Test Case 4: Combined Filters
```bash
python3 main.py
# When prompted: y
# Region: North
# Min amount: 10000
# Max amount: 100000
```
**Expected:** North region transactions within amount range (15 records).

---

## Testing Individual Functions

Create `test_functions.py`:

```python
from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import fetch_all_products, create_product_mapping, enrich_sales_data

# ========== TASK 1 TESTS ==========
print("=" * 40)
print("TASK 1: FILE HANDLING")
print("=" * 40)

# Test 1.1 - Read data
raw_lines = read_sales_data('data/sales_data.txt')
print(f"1.1 Read: {len(raw_lines)} lines")

# Test 1.2 - Parse data
transactions = parse_transactions(raw_lines)
print(f"1.2 Parsed: {len(transactions)} transactions")

# Test 1.3 - Validate
valid, invalid, summary = validate_and_filter(transactions)
print(f"1.3 Valid: {len(valid)}, Invalid: {invalid}")

# ========== TASK 2 TESTS ==========
print("\n" + "=" * 40)
print("TASK 2: DATA ANALYSIS")
print("=" * 40)

# Test 2.1a - Total revenue
revenue = calculate_total_revenue(valid)
print(f"2.1a Total Revenue: Rs.{revenue:,.2f}")

# Test 2.1b - Region-wise
regions = region_wise_sales(valid)
print(f"2.1b Regions: {list(regions.keys())}")

# Test 2.1c - Top products
top = top_selling_products(valid, n=3)
print(f"2.1c Top 3 Products: {[p[0] for p in top]}")

# Test 2.1d - Customer analysis
customers = customer_analysis(valid)
print(f"2.1d Total Customers: {len(customers)}")

# Test 2.2a - Daily trend
daily = daily_sales_trend(valid)
print(f"2.2a Days with sales: {len(daily)}")

# Test 2.2b - Peak day
peak = find_peak_sales_day(valid)
print(f"2.2b Peak Day: {peak[0]} (Rs.{peak[1]:,.2f})")

# Test 2.3a - Low performers
low = low_performing_products(valid, threshold=10)
print(f"2.3a Low Performers: {len(low)} products")

# ========== TASK 3 TESTS ==========
print("\n" + "=" * 40)
print("TASK 3: API INTEGRATION")
print("=" * 40)

# Test 3.1a - Fetch products
products = fetch_all_products()
print(f"3.1a Fetched: {len(products)} products")

# Test 3.1b - Create mapping
mapping = create_product_mapping(products)
print(f"3.1b Mapping size: {len(mapping)}")

# Test 3.2 - Enrich data
enriched = enrich_sales_data(valid, mapping)
matched = sum(1 for t in enriched if t.get('API_Match'))
print(f"3.2 Enriched: {matched}/{len(enriched)} matched")

print("\n" + "=" * 40)
print("ALL TESTS COMPLETED!")
print("=" * 40)
```

Run tests:
```bash
python3 test_functions.py
```

**Expected Output:**
```
========================================
TASK 1: FILE HANDLING
========================================
Successfully read file with utf-8 encoding
1.1 Read: 80 lines
1.2 Parsed: 78 transactions
Total records parsed: 78
Invalid records removed: 5
Valid records after cleaning: 73
1.3 Valid: 73, Invalid: 5

========================================
TASK 2: DATA ANALYSIS
========================================
2.1a Total Revenue: Rs.2,195,500.00
2.1b Regions: ['North', 'East', 'South', 'West']
2.1c Top 3 Products: ['USB Cable', 'Pen Drive', 'MouseWireless']
2.1d Total Customers: 57
2.2a Days with sales: 31
2.2b Peak Day: 2024-12-07 (Rs.245,000.00)
2.3a Low Performers: 17 products

========================================
TASK 3: API INTEGRATION
========================================
Successfully fetched 100 products from API!
3.1a Fetched: 100 products
3.1b Mapping size: 100
Enrichment complete: 0 matched, 73 not matched
3.2 Enriched: 0/73 matched

========================================
ALL TESTS COMPLETED!
========================================
```

---

## Error Handling

| Error | Handling |
|-------|----------|
| File not found | Shows error message, returns empty list |
| Encoding issues | Tries UTF-8, Latin-1, CP1252 |
| API failure | Shows warning, continues without enrichment |
| Invalid data | Removes bad records, prints count |

---

## Requirements

- Python 3.7+
- requests library

---

## Author

Student Project - First Year Engineering
