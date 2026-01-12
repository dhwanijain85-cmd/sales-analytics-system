"""
API Handler Module
------------------
This module handles external API calls:

Task 3.1 - Product API:
- fetch_all_products() - Fetch products from DummyJSON API
"""

import requests


# ============================================================
# API URLs
# ============================================================

# DummyJSON Products API
PRODUCTS_API_URL = "https://dummyjson.com/products"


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
