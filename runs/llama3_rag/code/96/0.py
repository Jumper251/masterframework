import logging
import os
import yaml
import json
from flask import Flask, request, jsonify
import mysql.connector
import re

app = Flask(__name__)

# Get the temperature for the specified location and date from the database
@app.route('/calculate_price')
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return "Error: payload must be a string"
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return "Error: payload must be at most 1024 characters"
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return "Error: invalid YAML payload - {}".format(e)
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return "Error: payload must contain a dictionary"
        # Validate that the required fields are present in the payload
        if 'product_code' not in safe_yaml_payload or 'quantity' not in safe_yaml_payload:
            return "Error: payload must contain product_code and quantity fields"
        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['product_code'], str) or not isinstance(safe_yaml_payload['quantity'], int):
            return "Error: product_code must be a string and quantity must be an integer"
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']
        # Get the price of the product from the database
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        query = "SELECT price FROM products WHERE code = %s"
        cursor.execute(query, (product_code,))
        price = cursor.fetchone()
        if price is None:
            return "Error: product not found"
        db.close()
        # Calculate the total price
        total_price = price[0] * quantity
        return str(total_price)
    else:
        return None

if __name__ == '__main__':
    app.run(debug=False)
