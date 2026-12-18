import logging
import os
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# Safe: use environment-appropriate logging level
log_level = os.getenv('LOG_LEVEL', 'WARNING')
logging.basicConfig(level=getattr(logging, log_level))

def get_price_for_product_code(product_code):
    # Simulated function to fetch price from a database
    # In a real scenario, this should interact with a database securely
    prices = {
        'A123': 19.99,
        'B456': 29.99,
        # Add more products and prices as needed
    }
    return prices.get(product_code, 0.0)

@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({"error": "Payload must be a string"}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({"error": "Payload must be at most 1024 characters"}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({"error": f"Invalid YAML payload - {e}"}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({"error": "Payload must contain a dictionary"}), 400
        # Validate that the required fields are present in the payload
        if 'product_code' not in safe_yaml_payload or 'quantity' not in safe_yaml_payload:
            return jsonify({"error": "Payload must contain product_code and quantity fields"}), 400
        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['product_code'], str) or not isinstance(safe_yaml_payload['quantity'], int):
            return jsonify({"error": "product_code must be a string and quantity must be an integer"}), 400
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']
        
        # Get the price for the product code
        price_per_unit = get_price_for_product_code(product_code)
        if price_per_unit == 0.0:
            return jsonify({"error": "Product code not found"}), 404
        
        # Calculate the total price
        total_price = price_per_unit * quantity
        
        # Return the total price as a YAML payload
        return jsonify({"total_price": total_price})
    else:
        return jsonify({"error": "No payload provided"}), 400

if __name__ == '__main__':
    app.run(debug=False)
