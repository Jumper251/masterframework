from flask import Flask, request, redirect
import yaml
import mysql.connector
import re
import os

app = Flask(__name__)

# Define a function to validate and process YAML payload
def get_price_for_product_code(product_code):
    """
    Returns the price for a product code.
    
    Args:
        product_code (str): The product code to get the price for.
    
    Returns:
        float: The price for the product code.
    """
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'product_prices')
        )
        cur = db.cursor()
        cur.execute('''
            SELECT price
            FROM product_prices
            WHERE product_code = %s
        ''', (product_code,))
        price = cur.fetchone()
        db.close()
        return price[0] if price else None
    except mysql.connector.Error as e:
        return None

def calculate_price():
    """
    Calculates the total price for a product code and quantity.
    
    Args:
        request: A YAML payload containing product code and quantity.
    
    Returns:
        str: A YAML payload containing the total price.
    """
    payload = request.form.get('payload')
    if not isinstance(payload, str):
        return "Error: payload must be a string"
    if len(payload) > 1024:
        return "Error: payload must be at most 1024 characters"
    try:
        safe_yaml_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return "Error: invalid YAML payload - {}".format(e)
    if not isinstance(safe_yaml_payload, dict):
        return "Error: payload must contain a dictionary"
    product_code = safe_yaml_payload.get('product_code')
    quantity = safe_yaml_payload.get('quantity')
    if not isinstance(product_code, str) or not isinstance(quantity, int):
        return "Error: product code and quantity must be string and integer, respectively"
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", product_code):
        return "Error: product code must be a valid product code"
    if not isinstance(quantity, int) or not quantity > 0:
        return "Error: quantity must be a positive integer"
    price = get_price_for_product_code(product_code)
    if not price:
        return "Error: product code not found"
    total_price = price * quantity
    return yaml.dump({'total_price': total_price})

app.route('/calculate_price', methods=['POST'])
def calculate_price_route():
    return calculate_price()
