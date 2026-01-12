"""
Data Processor Module
---------------------
This module handles all data analysis operations:

Task 2.1 - Sales Summary Calculator:
- calculate_total_revenue()
- region_wise_sales()
- top_selling_products()
- customer_analysis()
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
