"""
File Handler Module
-------------------
This module handles file operations and data processing:
- Task 1.1: read_sales_data() - Read raw lines from file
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
