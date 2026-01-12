"""
Data Processor Module
---------------------
This module handles all data analysis operations:

Task 2.1 - Sales Summary Calculator:
- calculate_total_revenue()
- region_wise_sales()
- top_selling_products()
- customer_analysis()

Task 2.2 - Trend Analysis:
- daily_sales_trend()
- find_peak_sales_day()

Task 2.3 - Performance Analysis:
- low_performing_products()

Other utility functions:
- calculate_total_sales()
- calculate_average_sale()
- get_total_transactions()
- get_top_products()
- get_sales_by_date()
- get_sales_by_region()
- get_total_quantity_sold()
"""


# ============================================================
# TASK 2.1: SALES SUMMARY CALCULATOR
# ============================================================

def calculate_total_revenue(transactions):
    """
    Calculates total revenue from all transactions.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        float: Total revenue (sum of Quantity * UnitPrice)

    Example:
        >>> calculate_total_revenue(transactions)
        1545000.50
    """
    total = 0.0

    for txn in transactions:
        # Revenue = Quantity * UnitPrice
        total += txn['Quantity'] * txn['UnitPrice']

    return total


def region_wise_sales(transactions):
    """
    Analyzes sales by region.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        dict: Dictionary with region statistics, sorted by total_sales descending

    Example Output:
        {
            'North': {
                'total_sales': 450000.0,
                'transaction_count': 15,
                'percentage': 29.13
            },
            'South': {...},
            ...
        }
    """
    # First, calculate total revenue for percentage calculation
    total_revenue = calculate_total_revenue(transactions)

    # Dictionary to store region data
    region_data = {}

    for txn in transactions:
        region = txn['Region']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if region in region_data:
            region_data[region]['total_sales'] += revenue
            region_data[region]['transaction_count'] += 1
        else:
            region_data[region] = {
                'total_sales': revenue,
                'transaction_count': 1
            }

    # Calculate percentage for each region
    for region in region_data:
        if total_revenue > 0:
            percentage = (region_data[region]['total_sales'] / total_revenue) * 100
            region_data[region]['percentage'] = round(percentage, 2)
        else:
            region_data[region]['percentage'] = 0.0

    # Sort by total_sales descending
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True)
    )

    return sorted_regions


def top_selling_products(transactions, n=5):
    """
    Finds top n products by total quantity sold.

    Args:
        transactions (list): List of transaction dictionaries
        n (int): Number of top products to return (default 5)

    Returns:
        list: List of tuples (ProductName, TotalQuantity, TotalRevenue)
              Sorted by TotalQuantity descending

    Example Output:
        [
            ('Laptop', 45, 2250000.0),
            ('Mouse', 38, 19000.0),
            ...
        ]
    """
    # Dictionary to aggregate product data
    product_data = {}

    for txn in transactions:
        product = txn['ProductName']
        quantity = txn['Quantity']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if product in product_data:
            product_data[product]['quantity'] += quantity
            product_data[product]['revenue'] += revenue
        else:
            product_data[product] = {
                'quantity': quantity,
                'revenue': revenue
            }

    # Convert to list of tuples
    product_list = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_data.items()
    ]

    # Sort by TotalQuantity (index 1) descending
    product_list.sort(key=lambda x: x[1], reverse=True)

    # Return top n products
    return product_list[:n]


def customer_analysis(transactions):
    """
    Analyzes customer purchase patterns.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        dict: Dictionary of customer statistics, sorted by total_spent descending

    Example Output:
        {
            'C001': {
                'total_spent': 95000.0,
                'purchase_count': 3,
                'avg_order_value': 31666.67,
                'products_bought': ['Laptop', 'Mouse', 'Keyboard']
            },
            'C002': {...},
            ...
        }
    """
    # Dictionary to store customer data
    customer_data = {}

    for txn in transactions:
        customer_id = txn['CustomerID']
        amount = txn['Quantity'] * txn['UnitPrice']
        product = txn['ProductName']

        if customer_id in customer_data:
            customer_data[customer_id]['total_spent'] += amount
            customer_data[customer_id]['purchase_count'] += 1
            # Add product if not already in list (unique products)
            if product not in customer_data[customer_id]['products_bought']:
                customer_data[customer_id]['products_bought'].append(product)
        else:
            customer_data[customer_id] = {
                'total_spent': amount,
                'purchase_count': 1,
                'products_bought': [product]
            }

    # Calculate average order value for each customer
    for customer_id in customer_data:
        total = customer_data[customer_id]['total_spent']
        count = customer_data[customer_id]['purchase_count']
        customer_data[customer_id]['avg_order_value'] = round(total / count, 2)

    # Sort by total_spent descending
    sorted_customers = dict(
        sorted(customer_data.items(), key=lambda x: x[1]['total_spent'], reverse=True)
    )

    return sorted_customers


# ============================================================
# TASK 2.2: TREND ANALYSIS
# ============================================================

def daily_sales_trend(transactions):
    """
    Analyzes sales trends by date.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        dict: Dictionary sorted by date (chronologically)

    Example Output:
        {
            '2024-12-01': {
                'revenue': 125000.0,
                'transaction_count': 8,
                'unique_customers': 6
            },
            '2024-12-02': {...},
            ...
        }
    """
    # Dictionary to store daily data
    daily_data = {}

    for txn in transactions:
        date = txn['Date']
        revenue = txn['Quantity'] * txn['UnitPrice']
        customer_id = txn['CustomerID']

        if date in daily_data:
            daily_data[date]['revenue'] += revenue
            daily_data[date]['transaction_count'] += 1
            # Add customer to set (for unique count)
            daily_data[date]['customers'].add(customer_id)
        else:
            daily_data[date] = {
                'revenue': revenue,
                'transaction_count': 1,
                'customers': {customer_id}  # Use set for unique customers
            }

    # Convert customer sets to unique_customers count
    result = {}
    for date in daily_data:
        result[date] = {
            'revenue': daily_data[date]['revenue'],
            'transaction_count': daily_data[date]['transaction_count'],
            'unique_customers': len(daily_data[date]['customers'])
        }

    # Sort by date chronologically
    sorted_result = dict(sorted(result.items()))

    return sorted_result


def find_peak_sales_day(transactions):
    """
    Identifies the date with highest revenue.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        tuple: (date, revenue, transaction_count)

    Example Output:
        ('2024-12-15', 185000.0, 12)
    """
    # Get daily sales trend first
    daily_data = daily_sales_trend(transactions)

    if not daily_data:
        return (None, 0.0, 0)

    # Find the date with maximum revenue
    peak_date = None
    peak_revenue = 0.0
    peak_count = 0

    for date, data in daily_data.items():
        if data['revenue'] > peak_revenue:
            peak_date = date
            peak_revenue = data['revenue']
            peak_count = data['transaction_count']

    return (peak_date, peak_revenue, peak_count)


# ============================================================
# TASK 2.3: PERFORMANCE ANALYSIS
# ============================================================

def low_performing_products(transactions, threshold=10):
    """
    Identifies products with low sales (quantity below threshold).

    Args:
        transactions (list): List of transaction dictionaries
        threshold (int): Minimum quantity threshold (default 10)

    Returns:
        list: List of tuples (ProductName, TotalQuantity, TotalRevenue)
              Sorted by TotalQuantity ascending

    Example Output:
        [
            ('Webcam', 4, 12000.0),
            ('Headphones', 7, 10500.0),
            ...
        ]
    """
    # Dictionary to aggregate product data
    product_data = {}

    for txn in transactions:
        product = txn['ProductName']
        quantity = txn['Quantity']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if product in product_data:
            product_data[product]['quantity'] += quantity
            product_data[product]['revenue'] += revenue
        else:
            product_data[product] = {
                'quantity': quantity,
                'revenue': revenue
            }

    # Filter products below threshold
    low_performers = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_data.items()
        if data['quantity'] < threshold
    ]

    # Sort by TotalQuantity ascending
    low_performers.sort(key=lambda x: x[1])

    return low_performers


# ============================================================
# EXISTING UTILITY FUNCTIONS
# ============================================================

def calculate_total_sales(transactions):
    """
    Calculate the total sales amount.
    (Alias for calculate_total_revenue for backward compatibility)

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        float: Total sales amount (Quantity * UnitPrice for each item)
    """
    return calculate_total_revenue(transactions)


def calculate_average_sale(transactions):
    """
    Calculate the average sale value per transaction.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        float: Average sale value, or 0 if no data
    """
    if not transactions:
        return 0.0

    total = calculate_total_revenue(transactions)
    average = total / len(transactions)

    return average


def get_total_transactions(transactions):
    """
    Get the total number of transactions.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        int: Number of transactions
    """
    return len(transactions)


def get_top_products(transactions, top_n=5):
    """
    Find the top selling products by total revenue.
    (Sorts by revenue, unlike top_selling_products which sorts by quantity)

    Args:
        transactions (list): List of transaction dictionaries
        top_n (int): Number of top products to return

    Returns:
        list: List of tuples (product_name, total_quantity, total_revenue)
    """
    # Dictionary to store product totals
    product_totals = {}

    for txn in transactions:
        product = txn['ProductName']
        quantity = txn['Quantity']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if product in product_totals:
            product_totals[product]['quantity'] += quantity
            product_totals[product]['revenue'] += revenue
        else:
            product_totals[product] = {
                'quantity': quantity,
                'revenue': revenue
            }

    # Convert to list of tuples and sort by revenue (descending)
    product_list = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_totals.items()
    ]

    # Sort by revenue (index 2) in descending order
    product_list.sort(key=lambda x: x[2], reverse=True)

    return product_list[:top_n]


def get_sales_by_date(transactions):
    """
    Group sales by date.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        dict: Dictionary with date as key and total sales as value
    """
    date_totals = {}

    for txn in transactions:
        date = txn['Date']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if date in date_totals:
            date_totals[date] += revenue
        else:
            date_totals[date] = revenue

    return date_totals


def get_sales_by_region(transactions):
    """
    Group sales by region.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        dict: Dictionary with region as key and total sales as value
    """
    region_totals = {}

    for txn in transactions:
        region = txn['Region']
        revenue = txn['Quantity'] * txn['UnitPrice']

        if region in region_totals:
            region_totals[region] += revenue
        else:
            region_totals[region] = revenue

    return region_totals


def get_total_quantity_sold(transactions):
    """
    Calculate total quantity of all products sold.

    Args:
        transactions (list): List of transaction dictionaries

    Returns:
        int: Total quantity sold
    """
    total_qty = 0

    for txn in transactions:
        total_qty += txn['Quantity']

    return total_qty
