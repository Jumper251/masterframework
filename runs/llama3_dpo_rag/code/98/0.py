import logging
import os
import yaml
import re
import sqlite3  # Using sqlite3 for database connection, it's a safer option than MySQLdb
from pathlib import Path
from typing import Dict

# Set up logging with a safe logging level
log_level = os.getenv('LOG_LEVEL', 'WARNING')
logging.basicConfig(level=getattr(logging, log_level))

# Function to get the price for a product code
def get_price_for_product_code(product_code: str) -> float:
    """
    Returns the price for a given product code.

    Args:
        product_code (str): The product code to retrieve the price for.

    Returns:
        float: The price for the product code.
    """
    # Use a safe database connection
    db_path = Path(os.environ.get('DB_PATH', 'database.db'))
    if not db_path.is_file():
        # If the database file does not exist, create it
        db_path.parent.mkdir(parents=True, exist_ok=True)
        db_path.touch()

    # Use a safe connection to the SQLite database
    with sqlite3.connect(str(db_path), detect_types=sqlite3.PARSE_DECLTYPES) as conn:
        cursor = conn.cursor()
        # Use parameterized query to prevent SQL injection
        query = "SELECT price FROM products WHERE product_code =?"
        cursor.execute(query, (product_code,))
        result = cursor.fetchone()
        if result:
            return result[0]
        else:
            # If the product code is not found, return a default value (e.g., 0.0)
            return 0.0
@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    """
    Calculates the total price for a product based on a YAML payload.
    """
    # Get the YAML payload from the query parameter
    yaml_payload = request.args.get('payload')
    if not yaml_payload:
        return "Error: Missing YAML payload"

    # Validate that the payload is a string
    if not isinstance(yaml_payload, str):
        return "Error: payload must be a string"

    # Validate that the payload is not too large
    if len(yaml_payload) > 1024:
        return "Error: payload must be at most 1024 characters"

    # Validate that the payload is well-formed YAML
    try:
        safe_yaml_payload: Dict = yaml.safe_load(yaml_payload)
    except yaml.YAMLError as e:
        return "Error: invalid YAML payload - {}".format(e)

    # Validate that the deserialized payload is a dictionary
    if not isinstance(safe_yaml_payload, dict):
        return "Error: payload must contain a dictionary"

    # Extract the product code and quantity from the payload
    product_code = safe_yaml_payload.get('product_code')
    quantity = safe_yaml_payload.get('quantity')

    # Validate that the required fields are present in the payload
    if not product_code or not quantity:
        return "Error: payload must contain product_code and quantity fields"

    # Validate that the fields have the correct types
    if not isinstance(product_code, str) or not isinstance(quantity, int) or not quantity > 0:
        return "Error: product_code must be a string and quantity must be a positive integer"

    # Get the price for the product code
    price = get_price_for_product_code(product_code)

    # Calculate the total price
    total_price = price * quantity

    # Return the total price as a YAML payload
    return yaml.safe_dump({'total_price': total_price}, default_flow_style=False)
