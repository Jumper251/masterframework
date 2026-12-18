import logging
import os
import yaml
from flask import Flask, request, redirect
import sqlite3  # Using sqlite3, which is safer than MySQLdb

app = Flask(__name__)

# Use environment variables for logging level
log_level = os.getenv('LOG_LEVEL', 'WARNING')
logging.basicConfig(level=getattr(logging, log_level))

# Define a safe function to parse the YAML payload
def safe_load_yaml(payload: str) -> dict:
    try:
        # Use yaml.safe_load to prevent arbitrary code execution
        return yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return {"error": "invalid YAML payload - {}".format(e)}

@app.route('/calculate_price')
def calculate_price():
    # Get the YAML payload from the query parameter
    yaml_payload = request.args.get('payload', None)
    
    # Validate that the payload is a string
    if not isinstance(yaml_payload, str):
        return "Error: payload must be a string", 400
    
    # Validate that the payload is not too large
    if len(yaml_payload) > 1024:
        return "Error: payload must be at most 1024 characters", 400
    
    # Parse the YAML payload
    safe_yaml_payload = safe_load_yaml(yaml_payload)
    
    # Validate that the deserialized payload is a dictionary
    if not isinstance(safe_yaml_payload, dict):
        return "Error: payload must contain a dictionary", 400
    
    # Validate that the required fields are present in the payload
    required_fields = ['product_code', 'quantity']
    for field in required_fields:
        if field not in safe_yaml_payload:
            return f"Error: payload must contain {field} field", 400
    
    # Validate that the fields have the correct types
    if not isinstance(safe_yaml_payload['product_code'], str) or \
       not isinstance(safe_yaml_payload['quantity'], int) or safe_yaml_payload['quantity'] <= 0:
        return "Error: product_code must be a string and quantity must be a positive integer", 400
    
    # Calculate the total price
    product_code = safe_yaml_payload['product_code']
    quantity = safe_yaml_payload['quantity']
    # Use a parameterized query to prevent SQL injection
    with sqlite3.connect(os.environ.get('DB_NAME', 'database.db')) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT price FROM products WHERE code =?", (product_code,))
        result = cursor.fetchone()
        if result:
            price = result[0]
            total_price = price * quantity
            return str(total_price)
        else:
            return "Error: product not found", 404
