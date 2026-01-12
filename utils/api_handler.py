"""
API Handler Module
------------------
This module handles external API calls:

Task 3.1 - Product API:
- fetch_all_products() - Fetch products from DummyJSON API
- create_product_mapping() - Create ID to product info mapping

Task 3.2 - Data Enrichment:
- enrich_sales_data() - Add API data to transactions
- save_enriched_data() - Save enriched data to file

Existing:
- get_exchange_rates() - Fetch currency exchange rates
- convert_currency() - Convert between currencies
"""

import requests


# ============================================================
# API URLs
# ============================================================

# Free exchange rate API (no API key required)
EXCHANGE_API_URL = "https://api.exchangerate-api.com/v4/latest/USD"

# DummyJSON Products API
PRODUCTS_API_URL = "https://dummyjson.com/products"

# Default exchange rates (fallback if API fails)
DEFAULT_RATES = {
    'USD': 1.0,
    'EUR': 0.85,
    'GBP': 0.73,
    'INR': 83.0,
    'JPY': 110.0
}


# ============================================================
# TASK 3.1a: FETCH ALL PRODUCTS
# ============================================================

def fetch_all_products():
    """
    Fetches all products from DummyJSON API.

    Returns:
        list: List of product dictionaries

    Expected Output Format:
        [
            {
                'id': 1,
                'title': 'iPhone 9',
                'category': 'smartphones',
                'brand': 'Apple',
                'price': 549,
                'rating': 4.69
            },
            ...
        ]

    Requirements:
        - Fetch all available products (use limit=100)
        - Handle connection errors with try-except
        - Return empty list if API fails
        - Print status message (success/failure)
    """
    try:
        # Fetch products with limit=100 to get all
        url = f"{PRODUCTS_API_URL}?limit=100"
        response = requests.get(url, timeout=10)

        # Check if request was successful
        if response.status_code == 200:
            data = response.json()
            products = data.get('products', [])

            # Extract only needed fields
            result = []
            for product in products:
                result.append({
                    'id': product.get('id'),
                    'title': product.get('title'),
                    'category': product.get('category'),
                    'brand': product.get('brand'),
                    'price': product.get('price'),
                    'rating': product.get('rating')
                })

            print(f"Successfully fetched {len(result)} products from API!")
            return result
        else:
            print(f"API returned status code: {response.status_code}")
            print("Failed to fetch products.")
            return []

    except requests.exceptions.Timeout:
        print("API request timed out. Could not fetch products.")
        return []

    except requests.exceptions.ConnectionError:
        print("Could not connect to API. Check your internet connection.")
        return []

    except Exception as e:
        print(f"Error fetching products: {e}")
        return []


# ============================================================
# TASK 3.1b: CREATE PRODUCT MAPPING
# ============================================================

def create_product_mapping(api_products):
    """
    Creates a mapping of product IDs to product info.

    Args:
        api_products (list): List from fetch_all_products()

    Returns:
        dict: Dictionary mapping product IDs to info

    Expected Output Format:
        {
            1: {'title': 'iPhone 9', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.69},
            2: {'title': 'iPhone X', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.44},
            ...
        }
    """
    mapping = {}

    for product in api_products:
        product_id = product.get('id')
        if product_id is not None:
            mapping[product_id] = {
                'title': product.get('title'),
                'category': product.get('category'),
                'brand': product.get('brand'),
                'rating': product.get('rating')
            }

    return mapping


# ============================================================
# TASK 3.2: ENRICH SALES DATA
# ============================================================

def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information.

    Args:
        transactions (list): List of transaction dictionaries
        product_mapping (dict): Dictionary from create_product_mapping()

    Returns:
        list: List of enriched transaction dictionaries

    Expected Output Format (each transaction):
        {
            'TransactionID': 'T001',
            'Date': '2024-12-01',
            'ProductID': 'P101',
            'ProductName': 'Laptop',
            'Quantity': 2,
            'UnitPrice': 45000.0,
            'CustomerID': 'C001',
            'Region': 'North',
            # NEW FIELDS ADDED FROM API:
            'API_Category': 'laptops',
            'API_Brand': 'Apple',
            'API_Rating': 4.7,
            'API_Match': True  # True if enrichment successful, False otherwise
        }

    Enrichment Logic:
        - Extract numeric ID from ProductID (P101 → 101, P5 → 5)
        - If ID exists in product_mapping, add API fields
        - If ID doesn't exist, set API_Match to False and other fields to None
        - Handle all errors gracefully
    """
    enriched = []
    match_count = 0
    no_match_count = 0

    for txn in transactions:
        # Create a copy of the transaction
        enriched_txn = txn.copy()

        try:
            # Extract numeric ID from ProductID (P101 → 101)
            product_id_str = txn.get('ProductID', '')
            numeric_id = int(product_id_str[1:]) if product_id_str.startswith('P') else None

            # Check if ID exists in mapping
            if numeric_id is not None and numeric_id in product_mapping:
                api_data = product_mapping[numeric_id]
                enriched_txn['API_Category'] = api_data.get('category')
                enriched_txn['API_Brand'] = api_data.get('brand')
                enriched_txn['API_Rating'] = api_data.get('rating')
                enriched_txn['API_Match'] = True
                match_count += 1
            else:
                # No match found
                enriched_txn['API_Category'] = None
                enriched_txn['API_Brand'] = None
                enriched_txn['API_Rating'] = None
                enriched_txn['API_Match'] = False
                no_match_count += 1

        except (ValueError, IndexError, TypeError):
            # Handle any parsing errors
            enriched_txn['API_Category'] = None
            enriched_txn['API_Brand'] = None
            enriched_txn['API_Rating'] = None
            enriched_txn['API_Match'] = False
            no_match_count += 1

        enriched.append(enriched_txn)

    print(f"Enrichment complete: {match_count} matched, {no_match_count} not matched")

    return enriched


def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched transactions back to file.

    Args:
        enriched_transactions (list): List from enrich_sales_data()
        filename (str): Output file path

    Expected File Format:
        TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match
        T001|2024-12-01|P101|Laptop|2|45000.0|C001|North|laptops|Apple|4.7|True
        ...

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Define header
        header = "TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match"

        # Build lines
        lines = [header]

        for txn in enriched_transactions:
            # Handle None values - convert to empty string
            api_category = txn.get('API_Category') if txn.get('API_Category') is not None else ''
            api_brand = txn.get('API_Brand') if txn.get('API_Brand') is not None else ''
            api_rating = txn.get('API_Rating') if txn.get('API_Rating') is not None else ''
            api_match = txn.get('API_Match', False)

            line = (
                f"{txn.get('TransactionID', '')}|"
                f"{txn.get('Date', '')}|"
                f"{txn.get('ProductID', '')}|"
                f"{txn.get('ProductName', '')}|"
                f"{txn.get('Quantity', '')}|"
                f"{txn.get('UnitPrice', '')}|"
                f"{txn.get('CustomerID', '')}|"
                f"{txn.get('Region', '')}|"
                f"{api_category}|"
                f"{api_brand}|"
                f"{api_rating}|"
                f"{api_match}"
            )
            lines.append(line)

        # Write to file
        with open(filename, 'w') as file:
            file.write('\n'.join(lines))

        print(f"Enriched data saved to: {filename}")
        return True

    except IOError as e:
        print(f"Error saving enriched data: {e}")
        return False


# ============================================================
# EXISTING: EXCHANGE RATE FUNCTIONS
# ============================================================

def get_exchange_rates():
    """
    Fetch current exchange rates from the API.

    Returns:
        dict: Dictionary of currency codes and their rates
              Returns default rates if API call fails
    """
    try:
        # Make API request
        response = requests.get(EXCHANGE_API_URL, timeout=10)

        # Check if request was successful
        if response.status_code == 200:
            data = response.json()
            print("Successfully fetched live exchange rates!")
            return data.get('rates', DEFAULT_RATES)
        else:
            print(f"API returned status code: {response.status_code}")
            print("Using default exchange rates.")
            return DEFAULT_RATES

    except requests.exceptions.Timeout:
        print("API request timed out. Using default rates.")
        return DEFAULT_RATES

    except requests.exceptions.ConnectionError:
        print("Could not connect to API. Using default rates.")
        return DEFAULT_RATES

    except Exception as e:
        print(f"Error fetching exchange rates: {e}")
        print("Using default exchange rates.")
        return DEFAULT_RATES


def convert_currency(amount, from_currency, to_currency, rates=None):
    """
    Convert an amount from one currency to another.

    Args:
        amount (float): Amount to convert
        from_currency (str): Source currency code (e.g., 'USD')
        to_currency (str): Target currency code (e.g., 'EUR')
        rates (dict): Exchange rates dictionary (optional)

    Returns:
        float: Converted amount, or original amount if conversion fails
    """
    # Get rates if not provided
    if rates is None:
        rates = get_exchange_rates()

    # Check if both currencies are in rates
    if from_currency not in rates or to_currency not in rates:
        print(f"Warning: Currency not found. Returning original amount.")
        return amount

    # Convert: first to USD, then to target currency
    # (API rates are based on USD)
    if from_currency == 'USD':
        converted = amount * rates[to_currency]
    else:
        # Convert to USD first, then to target
        usd_amount = amount / rates[from_currency]
        converted = usd_amount * rates[to_currency]

    return converted


def get_available_currencies(rates=None):
    """
    Get list of available currencies.

    Args:
        rates (dict): Exchange rates dictionary (optional)

    Returns:
        list: List of available currency codes
    """
    if rates is None:
        rates = DEFAULT_RATES

    return list(rates.keys())
