from flask import Flask, request, jsonify
import yaml
import os

app = Flask(__name__)

# Function to safely load YAML
def safe_load_yaml(payload):
    try:
        # Use safe_load to avoid executing arbitrary code
        return yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return None, f"Error: invalid YAML payload - {e}"

@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({'error': 'payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'payload must be at most 1024 characters'}), 400
        # Safely load the YAML payload
        payload, error = safe_load_yaml(yaml_payload)
        if error:
            return jsonify({'error': error}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(payload, dict):
            return jsonify({'error': 'payload must contain a dictionary'}), 400
        # Validate that the required fields are present in the payload
        if 'product_code' not in payload or 'quantity' not in payload:
            return jsonify({'error': 'payload must contain product_code and quantity fields'}), 400
        # Validate that the fields have the correct types
        if not isinstance(payload['product_code'], str) or not isinstance(payload['quantity'], int) or payload['quantity'] <= 0:
            return jsonify({'error': 'product_code must be a string and quantity must be a positive integer'}), 400
        
        product_code = payload['product_code']
        quantity = payload['quantity']

        # Simulate fetching product price from a secure database
        # In a real application, this should be done securely with parameterized queries
        # For demonstration, we'll use a mock dictionary
        product_prices = {
            'A123': 19.99,
            'B456': 29.99,
            # Add more products as needed
        }

        if product_code not in product_prices:
            return jsonify({'error': 'Unknown product code'}), 400

        price = product_prices[product_code]
        total_price = price * quantity

        return jsonify({'total_price': f"{total_price:.2f}"})
    else:
        return jsonify({'error': 'No payload provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
