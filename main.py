"""
Sales Analytics System
----------------------
Main entry point for the sales analytics application.

This program:
1. Reads sales data from a pipe-delimited text file (Task 1.1)
2. Parses and cleans the data (Task 1.2)
3. Validates and optionally filters the data (Task 1.3)
4. Performs data analysis (Task 2)
5. Fetches products from API and enriches data (Task 3)
6. Generates a comprehensive report (Task 4)
"""

# Import our custom modules
from utils.file_handler import (
    read_sales_data,
    parse_transactions,
    validate_and_filter,
    generate_sales_report
)
from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)


# File paths
INPUT_FILE = "data/sales_data.txt"
OUTPUT_FILE = "output/sales_report.txt"
ENRICHED_FILE = "data/enriched_sales_data.txt"


def get_filter_options(transactions):
    """
    Display available filter options to user.

    Args:
        transactions (list): List of parsed transactions

    Returns:
        tuple: (regions_list, min_amount, max_amount)
    """
    # Get unique regions (only non-empty ones)
    regions = set()
    amounts = []

    for txn in transactions:
        region = txn.get('Region', '').strip()
        if region:
            regions.add(region)

        # Only include positive amounts
        quantity = txn.get('Quantity', 0)
        price = txn.get('UnitPrice', 0)
        if quantity > 0 and price > 0:
            amount = quantity * price
            amounts.append(amount)

    regions_list = sorted(list(regions))
    min_amount = min(amounts) if amounts else 0
    max_amount = max(amounts) if amounts else 0

    return regions_list, min_amount, max_amount


def ask_for_filters(regions_list, min_amount, max_amount):
    """
    Ask user if they want to filter data.

    Args:
        regions_list (list): Available regions
        min_amount (float): Minimum transaction amount
        max_amount (float): Maximum transaction amount

    Returns:
        tuple: (region_filter, min_filter, max_filter) or (None, None, None)
    """
    print(f"    Regions: {', '.join(regions_list)}")
    print(f"    Amount Range: Rs.{min_amount:,.2f} - Rs.{max_amount:,.2f}")
    print()

    try:
        choice = input("    Do you want to filter data? (y/n): ").strip().lower()

        if choice == 'y':
            print()

            # Ask for region filter
            region_input = input(f"    Enter region to filter (or press Enter to skip): ").strip()
            region_filter = region_input if region_input and region_input in regions_list else None

            if region_input and region_input not in regions_list:
                print(f"    Warning: '{region_input}' not found. Skipping region filter.")

            # Ask for minimum amount
            min_input = input(f"    Enter minimum amount (or press Enter to skip): ").strip()
            min_filter = None
            if min_input:
                try:
                    min_filter = float(min_input.replace(',', ''))
                except ValueError:
                    print("    Warning: Invalid number. Skipping minimum filter.")

            # Ask for maximum amount
            max_input = input(f"    Enter maximum amount (or press Enter to skip): ").strip()
            max_filter = None
            if max_input:
                try:
                    max_filter = float(max_input.replace(',', ''))
                except ValueError:
                    print("    Warning: Invalid number. Skipping maximum filter.")

            return region_filter, min_filter, max_filter

        return None, None, None

    except EOFError:
        # Handle non-interactive mode
        return None, None, None


def main():
    """
    Main execution function.

    Workflow:
    1. Print welcome message
    2. Read sales data file (handle encoding)
    3. Parse and clean transactions
    4. Display filter options to user
    5. If yes, ask for filter criteria and apply
    6. Validate transactions
    7. Display validation summary
    8. Perform all data analyses
    9. Fetch products from API
    10. Enrich sales data with API info
    11. Save enriched data to file
    12. Generate comprehensive report
    13. Print success message with file locations
    """
    try:
        # =========================================================
        # WELCOME MESSAGE
        # =========================================================
        print()
        print("=" * 50)
        print("         SALES ANALYTICS SYSTEM")
        print("=" * 50)
        print()

        # =========================================================
        # STEP 1: Read sales data file
        # =========================================================
        print("[1/10] Reading sales data...")

        raw_lines = read_sales_data(INPUT_FILE)

        if not raw_lines:
            print("X Error: No data found. Exiting.")
            return

        print(f"    Done! Read {len(raw_lines)} records")
        print()

        # =========================================================
        # STEP 2: Parse and clean transactions
        # =========================================================
        print("[2/10] Parsing and cleaning data...")

        transactions = parse_transactions(raw_lines)

        if not transactions:
            print("X Error: Could not parse any transactions. Exiting.")
            return

        print(f"    Done! Parsed {len(transactions)} records")
        print()

        # =========================================================
        # STEP 3: Display filter options
        # =========================================================
        print("[3/10] Filter Options Available:")

        regions_list, min_amount, max_amount = get_filter_options(transactions)
        region_filter, min_filter, max_filter = ask_for_filters(regions_list, min_amount, max_amount)

        print()

        # =========================================================
        # STEP 4: Validate and filter transactions
        # =========================================================
        print("[4/10] Validating transactions...")

        valid_transactions, invalid_count, summary = validate_and_filter(
            transactions,
            region=region_filter,
            min_amount=min_filter,
            max_amount=max_filter
        )

        if not valid_transactions:
            print("X Error: No valid transactions after filtering. Exiting.")
            return

        print(f"    Done! Valid: {len(valid_transactions)} | Invalid: {invalid_count}")

        # Show filter summary if filters were applied
        if region_filter or min_filter or max_filter:
            print(f"    Filters applied:")
            if region_filter:
                print(f"      - Region: {region_filter}")
            if min_filter:
                print(f"      - Min Amount: Rs.{min_filter:,.2f}")
            if max_filter:
                print(f"      - Max Amount: Rs.{max_filter:,.2f}")
            print(f"    Filtered by region: {summary['filtered_by_region']}")
            print(f"    Filtered by amount: {summary['filtered_by_amount']}")

        print()

        # =========================================================
        # STEP 5: Perform data analysis
        # =========================================================
        print("[5/10] Analyzing sales data...")

        # Call all analysis functions
        total_revenue = calculate_total_revenue(valid_transactions)
        regions = region_wise_sales(valid_transactions)
        top_products = top_selling_products(valid_transactions, n=5)
        customers = customer_analysis(valid_transactions)
        daily_trend = daily_sales_trend(valid_transactions)
        peak_day = find_peak_sales_day(valid_transactions)
        low_performers = low_performing_products(valid_transactions, threshold=10)

        print(f"    Done! Total Revenue: Rs.{total_revenue:,.2f}")
        print(f"    Peak Sales Day: {peak_day[0]} (Rs.{peak_day[1]:,.2f})")
        print()

        # =========================================================
        # STEP 6: Fetch products from API
        # =========================================================
        print("[6/10] Fetching product data from API...")

        api_products = fetch_all_products()

        if api_products:
            print(f"    Done! Fetched {len(api_products)} products")
        else:
            print("    Warning: Could not fetch products from API")

        print()

        # =========================================================
        # STEP 7: Enrich sales data
        # =========================================================
        print("[7/10] Enriching sales data...")

        enriched_transactions = None

        if api_products:
            product_mapping = create_product_mapping(api_products)
            enriched_transactions = enrich_sales_data(valid_transactions, product_mapping)

            # Count matches
            matched = sum(1 for txn in enriched_transactions if txn.get('API_Match', False))
            total = len(enriched_transactions)
            percentage = (matched / total * 100) if total > 0 else 0

            print(f"    Done! Enriched {matched}/{total} transactions ({percentage:.1f}%)")
        else:
            print("    Skipped (no API data available)")

        print()

        # =========================================================
        # STEP 8: Save enriched data
        # =========================================================
        print("[8/10] Saving enriched data...")

        if enriched_transactions:
            success = save_enriched_data(enriched_transactions, ENRICHED_FILE)
            if success:
                print(f"    Done! Saved to: {ENRICHED_FILE}")
            else:
                print("    Warning: Could not save enriched data")
        else:
            print("    Skipped (no enriched data available)")

        print()

        # =========================================================
        # STEP 9: Generate comprehensive report
        # =========================================================
        print("[9/10] Generating report...")

        success = generate_sales_report(valid_transactions, enriched_transactions, OUTPUT_FILE)

        if success:
            print(f"    Done! Report saved to: {OUTPUT_FILE}")
        else:
            print("    Warning: Could not generate report")

        print()

        # =========================================================
        # STEP 10: Complete
        # =========================================================
        print("[10/10] Process Complete!")
        print()
        print("=" * 50)
        print("                 SUMMARY")
        print("=" * 50)
        print(f"  Total Transactions Processed: {len(valid_transactions)}")
        print(f"  Total Revenue: Rs.{total_revenue:,.2f}")
        print(f"  Report Location: {OUTPUT_FILE}")
        if enriched_transactions:
            print(f"  Enriched Data: {ENRICHED_FILE}")
        print("=" * 50)
        print()

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")

    except Exception as e:
        print(f"\nX Error: An unexpected error occurred: {e}")
        print("Please check your input files and try again.")


# Run the program
if __name__ == "__main__":
    main()
