"""
File Handler Module
-------------------
This module handles file operations and data processing:
- Task 1.1: read_sales_data() - Read raw lines from file
- Task 1.2: parse_transactions() - Parse and clean data
- Task 1.3: validate_and_filter() - Validate and filter transactions
- write_report() - Write reports to output files
"""

import os


# ============================================================
# TASK 1.1: READ SALES DATA
# ============================================================

def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues.

    Args:
        filename (str): Path to the sales data file

    Returns:
        list: List of raw lines (strings), excluding header and empty lines

    Expected Output Format:
        ['T001|2024-12-01|P101|Laptop|2|45000|C001|North', ...]

    Requirements:
        - Use 'with' statement
        - Handle different encodings (try 'utf-8', 'latin-1', 'cp1252')
        - Handle FileNotFoundError with appropriate error message
        - Skip the header row
        - Remove empty lines
    """
    raw_lines = []

    # Try different encodings
    encodings = ['utf-8', 'latin-1', 'cp1252']

    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                # Read all lines
                all_lines = file.readlines()

                # Skip header (first line) and process remaining
                for line in all_lines[1:]:
                    # Strip whitespace
                    cleaned_line = line.strip()

                    # Skip empty lines
                    if cleaned_line:
                        raw_lines.append(cleaned_line)

                # Successfully read file
                print(f"Successfully read file with {encoding} encoding")
                return raw_lines

        except UnicodeDecodeError:
            # Try next encoding
            continue

        except FileNotFoundError:
            print(f"Error: File '{filename}' not found!")
            return []

    # If all encodings failed
    print("Error: Could not decode file with any supported encoding")
    return []


# ============================================================
# TASK 1.2: PARSE AND CLEAN DATA
# ============================================================

def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries.

    Args:
        raw_lines (list): List of raw strings from read_sales_data()

    Returns:
        list: List of dictionaries with keys:
              ['TransactionID', 'Date', 'ProductID', 'ProductName',
               'Quantity', 'UnitPrice', 'CustomerID', 'Region']

    Expected Output Format:
        [
            {
                'TransactionID': 'T001',
                'Date': '2024-12-01',
                'ProductID': 'P101',
                'ProductName': 'Laptop',
                'Quantity': 2,           # int type
                'UnitPrice': 45000.0,    # float type
                'CustomerID': 'C001',
                'Region': 'North'
            },
            ...
        ]

    Requirements:
        - Split by pipe delimiter '|'
        - Handle commas within ProductName (remove or replace)
        - Remove commas from numeric fields and convert to proper types
        - Convert Quantity to int
        - Convert UnitPrice to float
        - Skip rows with incorrect number of fields
    """
    transactions = []

    for line in raw_lines:
        # Split by pipe delimiter
        parts = line.split('|')

        # Skip rows with incorrect number of fields (need exactly 8)
        if len(parts) != 8:
            continue

        try:
            # Clean ProductName - remove commas
            product_name = parts[3].strip().replace(',', '')

            # Clean Quantity - remove commas and convert to int
            quantity_str = parts[4].strip().replace(',', '')
            quantity = int(float(quantity_str))

            # Clean UnitPrice - remove commas and convert to float
            price_str = parts[5].strip().replace(',', '')
            unit_price = float(price_str)

            # Create transaction dictionary
            transaction = {
                'TransactionID': parts[0].strip(),
                'Date': parts[1].strip(),
                'ProductID': parts[2].strip(),
                'ProductName': product_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': parts[6].strip(),
                'Region': parts[7].strip()
            }

            transactions.append(transaction)

        except (ValueError, IndexError):
            # Skip rows that can't be parsed
            continue

    return transactions


# ============================================================
# TASK 1.3: VALIDATE AND FILTER
# ============================================================

def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters.

    Args:
        transactions (list): List of transaction dictionaries
        region (str): Filter by specific region (optional)
        min_amount (float): Minimum transaction amount (Quantity * UnitPrice) (optional)
        max_amount (float): Maximum transaction amount (optional)

    Returns:
        tuple: (valid_transactions, invalid_count, filter_summary)

    Expected Output Format:
        (
            [list of valid filtered transactions],
            5,  # count of invalid transactions
            {
                'total_input': 100,
                'invalid': 5,
                'filtered_by_region': 20,
                'filtered_by_amount': 10,
                'final_count': 65
            }
        )

    Validation Rules:
        - Quantity must be > 0
        - UnitPrice must be > 0
        - All required fields must be present
        - TransactionID must start with 'T'
        - ProductID must start with 'P'
        - CustomerID must start with 'C'

    Filter Display:
        - Print available regions to user before filtering
        - Print transaction amount range (min/max) to user
        - Show count of records after each filter applied
    """
    total_input = len(transactions)
    valid_transactions = []
    invalid_count = 0

    # Step 1: Validate all transactions
    for txn in transactions:
        if _is_valid_transaction(txn):
            valid_transactions.append(txn)
        else:
            invalid_count += 1

    # Print required output (as per task spec)
    print(f"Total records parsed: {total_input}")
    print(f"Invalid records removed: {invalid_count}")
    print(f"Valid records after cleaning: {len(valid_transactions)}")

    # Track filtering counts
    filtered_by_region = 0
    filtered_by_amount = 0

    # Step 2: Apply region filter (if specified)
    if region is not None:
        before_filter = len(valid_transactions)
        valid_transactions = [
            txn for txn in valid_transactions
            if txn['Region'].lower() == region.lower()
        ]
        filtered_by_region = before_filter - len(valid_transactions)

    # Step 3: Apply amount filters (if specified)
    if min_amount is not None or max_amount is not None:
        before_filter = len(valid_transactions)

        filtered_list = []
        for txn in valid_transactions:
            amount = txn['Quantity'] * txn['UnitPrice']

            # Check min amount
            if min_amount is not None and amount < min_amount:
                continue

            # Check max amount
            if max_amount is not None and amount > max_amount:
                continue

            filtered_list.append(txn)

        valid_transactions = filtered_list
        filtered_by_amount = before_filter - len(valid_transactions)

    # Build summary
    filter_summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region,
        'filtered_by_amount': filtered_by_amount,
        'final_count': len(valid_transactions)
    }

    return (valid_transactions, invalid_count, filter_summary)


def _is_valid_transaction(txn):
    """
    Helper function to check if a transaction is valid.

    Validation Rules:
        - Quantity must be > 0
        - UnitPrice must be > 0
        - All required fields must be present
        - TransactionID must start with 'T'
        - ProductID must start with 'P'
        - CustomerID must start with 'C'

    Args:
        txn (dict): Transaction dictionary

    Returns:
        bool: True if valid, False otherwise
    """
    # Check all required fields are present and not empty
    required_fields = ['TransactionID', 'Date', 'ProductID', 'ProductName',
                       'Quantity', 'UnitPrice', 'CustomerID', 'Region']

    for field in required_fields:
        if field not in txn:
            return False
        if isinstance(txn[field], str) and not txn[field].strip():
            return False

    # TransactionID must start with 'T'
    if not txn['TransactionID'].startswith('T'):
        return False

    # ProductID must start with 'P'
    if not txn['ProductID'].startswith('P'):
        return False

    # CustomerID must start with 'C'
    if not txn['CustomerID'].startswith('C'):
        return False

    # Quantity must be > 0
    if txn['Quantity'] <= 0:
        return False

    # UnitPrice must be > 0
    if txn['UnitPrice'] <= 0:
        return False

    return True


# ============================================================
# FILE WRITING FUNCTIONS
# ============================================================

def write_report(report_content, output_path):
    """
    Write the analysis report to a file.

    Args:
        report_content (str): The report text to write
        output_path (str): Path where report will be saved

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Create output directory if it doesn't exist
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Write the report
        with open(output_path, 'w') as file:
            file.write(report_content)

        print(f"Report saved to: {output_path}")
        return True

    except IOError as e:
        print(f"Error writing report: {e}")
        return False


# ============================================================
# TASK 4.1: GENERATE COMPREHENSIVE SALES REPORT
# ============================================================

def generate_sales_report(transactions, enriched_transactions=None, output_file='output/sales_report.txt'):
    """
    Generates a comprehensive formatted text report.

    Args:
        transactions (list): List of valid transaction dictionaries
        enriched_transactions (list): List of enriched transactions (optional)
        output_file (str): Output file path

    Returns:
        bool: True if successful, False otherwise

    Report Sections:
        1. HEADER - Title, date, records count
        2. OVERALL SUMMARY - Revenue, transactions, avg order value, date range
        3. REGION-WISE PERFORMANCE - Sales by region with percentages
        4. TOP 5 PRODUCTS - By revenue
        5. TOP 5 CUSTOMERS - By total spent
        6. DAILY SALES TREND - Date-wise breakdown
        7. PRODUCT PERFORMANCE ANALYSIS - Best day, low performers, avg per region
        8. API ENRICHMENT SUMMARY - Enrichment stats
    """
    from datetime import datetime

    # Import data processor functions
    from utils.data_processor import (
        calculate_total_revenue,
        region_wise_sales,
        get_top_products,
        customer_analysis,
        daily_sales_trend,
        find_peak_sales_day,
        low_performing_products
    )

    # Calculate all metrics
    total_revenue = calculate_total_revenue(transactions)
    total_transactions = len(transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions > 0 else 0

    # Get date range
    dates = [txn['Date'] for txn in transactions]
    min_date = min(dates) if dates else 'N/A'
    max_date = max(dates) if dates else 'N/A'

    # Get analysis data
    regions = region_wise_sales(transactions)
    top_products = get_top_products(transactions, top_n=5)
    customers = customer_analysis(transactions)
    daily_trend = daily_sales_trend(transactions)
    peak_day = find_peak_sales_day(transactions)
    low_performers = low_performing_products(transactions, threshold=10)

    # Build report lines
    lines = []

    # =========================================================
    # SECTION 1: HEADER
    # =========================================================
    lines.append("=" * 50)
    lines.append("           SALES ANALYTICS REPORT")
    lines.append(f"         Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"         Records Processed: {total_transactions}")
    lines.append("=" * 50)
    lines.append("")

    # =========================================================
    # SECTION 2: OVERALL SUMMARY
    # =========================================================
    lines.append("OVERALL SUMMARY")
    lines.append("-" * 50)
    lines.append(f"Total Revenue:        ₹{total_revenue:,.2f}")
    lines.append(f"Total Transactions:   {total_transactions}")
    lines.append(f"Average Order Value:  ₹{avg_order_value:,.2f}")
    lines.append(f"Date Range:           {min_date} to {max_date}")
    lines.append("")

    # =========================================================
    # SECTION 3: REGION-WISE PERFORMANCE
    # =========================================================
    lines.append("REGION-WISE PERFORMANCE")
    lines.append("-" * 50)
    lines.append(f"{'Region':<10} {'Sales':>15} {'% of Total':>12} {'Transactions':>14}")
    lines.append("-" * 50)

    for region, data in regions.items():
        sales_str = f"₹{data['total_sales']:,.2f}"
        pct_str = f"{data['percentage']:.2f}%"
        lines.append(f"{region:<10} {sales_str:>15} {pct_str:>12} {data['transaction_count']:>14}")

    lines.append("")

    # =========================================================
    # SECTION 4: TOP 5 PRODUCTS
    # =========================================================
    lines.append("TOP 5 PRODUCTS (by Revenue)")
    lines.append("-" * 50)
    lines.append(f"{'Rank':<6} {'Product Name':<20} {'Qty Sold':>10} {'Revenue':>14}")
    lines.append("-" * 50)

    for i, (name, qty, revenue) in enumerate(top_products, start=1):
        # Truncate long names
        display_name = name[:18] + '..' if len(name) > 20 else name
        revenue_str = f"₹{revenue:,.2f}"
        lines.append(f"{i:<6} {display_name:<20} {qty:>10} {revenue_str:>14}")

    lines.append("")

    # =========================================================
    # SECTION 5: TOP 5 CUSTOMERS
    # =========================================================
    lines.append("TOP 5 CUSTOMERS (by Total Spent)")
    lines.append("-" * 50)
    lines.append(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':>15} {'Order Count':>12}")
    lines.append("-" * 50)

    # Get top 5 customers
    customer_list = list(customers.items())[:5]
    for i, (cust_id, data) in enumerate(customer_list, start=1):
        spent_str = f"₹{data['total_spent']:,.2f}"
        lines.append(f"{i:<6} {cust_id:<15} {spent_str:>15} {data['purchase_count']:>12}")

    lines.append("")

    # =========================================================
    # SECTION 6: DAILY SALES TREND
    # =========================================================
    lines.append("DAILY SALES TREND")
    lines.append("-" * 50)
    lines.append(f"{'Date':<12} {'Revenue':>15} {'Transactions':>14} {'Unique Customers':>18}")
    lines.append("-" * 50)

    for date, data in daily_trend.items():
        revenue_str = f"₹{data['revenue']:,.2f}"
        lines.append(f"{date:<12} {revenue_str:>15} {data['transaction_count']:>14} {data['unique_customers']:>18}")

    lines.append("")

    # =========================================================
    # SECTION 7: PRODUCT PERFORMANCE ANALYSIS
    # =========================================================
    lines.append("PRODUCT PERFORMANCE ANALYSIS")
    lines.append("-" * 50)

    # Best selling day
    if peak_day[0]:
        lines.append(f"Best Selling Day:     {peak_day[0]}")
        lines.append(f"  - Revenue:          ₹{peak_day[1]:,.2f}")
        lines.append(f"  - Transactions:     {peak_day[2]}")
    lines.append("")

    # Low performing products
    lines.append("Low Performing Products (Qty < 10):")
    if low_performers:
        for name, qty, revenue in low_performers[:5]:
            lines.append(f"  - {name}: {qty} units (₹{revenue:,.2f})")
    else:
        lines.append("  None")
    lines.append("")

    # Average transaction value per region
    lines.append("Average Transaction Value per Region:")
    for region, data in regions.items():
        if data['transaction_count'] > 0:
            avg_txn = data['total_sales'] / data['transaction_count']
            lines.append(f"  - {region}: ₹{avg_txn:,.2f}")

    lines.append("")

    # =========================================================
    # SECTION 8: API ENRICHMENT SUMMARY
    # =========================================================
    lines.append("API ENRICHMENT SUMMARY")
    lines.append("-" * 50)

    if enriched_transactions:
        # Count matches
        matched = sum(1 for txn in enriched_transactions if txn.get('API_Match', False))
        not_matched = len(enriched_transactions) - matched
        success_rate = (matched / len(enriched_transactions) * 100) if enriched_transactions else 0

        lines.append(f"Total Products Enriched:  {matched}")
        lines.append(f"Products Not Matched:     {not_matched}")
        lines.append(f"Success Rate:             {success_rate:.2f}%")
        lines.append("")

        # List products that couldn't be enriched (first 10)
        if not_matched > 0:
            lines.append("Products Not Enriched (first 10):")
            unmatched_products = set()
            for txn in enriched_transactions:
                if not txn.get('API_Match', False):
                    unmatched_products.add(txn.get('ProductName', 'Unknown'))
                if len(unmatched_products) >= 10:
                    break
            for product in list(unmatched_products)[:10]:
                lines.append(f"  - {product}")
    else:
        lines.append("No enrichment data available.")
        lines.append("Run API enrichment to see this section.")

    lines.append("")

    # =========================================================
    # FOOTER
    # =========================================================
    lines.append("=" * 50)
    lines.append("              END OF REPORT")
    lines.append("=" * 50)

    # Join all lines
    report_content = '\n'.join(lines)

    # Write to file
    return write_report(report_content, output_file)
