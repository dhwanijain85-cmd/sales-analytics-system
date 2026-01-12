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
