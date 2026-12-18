from flask import Flask, request, jsonify
import yaml
import os

app = Flask(__name__)

def get_price_for_product_code(product_code):
    # This function should interact with a database or another service to get the price
    # For demonstration purposes, let's assume we have a dictionary of prices
    prices = {
        'A123': 19.99,
        'B456': 29.99,
        'C789': 39.99
    }
    return prices.get(product_code, None)

@app.route('/api/calculate_price')
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({"error": "payload must be a string"}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({"error": "payload must be at most 1024 characters"}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({"error": f"invalid YAML payload - {e}"}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({"error": "payload must contain a dictionary"}), 400
        # Validate that the required fields are present in the payload
        if 'product_code' not in safe_yaml_payload or 'quantity' not in safe_yaml_payload:
            return jsonify({"error": "payload must contain product_code and quantity fields"}), 400
        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['product_code'], str) or not isinstance(safe_yaml_payload['quantity'], int) or safe_yaml_payload['quantity'] <= 0:
            return jsonify({"error": "product_code must be a string and quantity must be a positive integer"}), 400
        
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']
        
        price = get_price_for_product_code(product_code)
        if price is None:
            return jsonify({"error": "product code not found"}), 404
        
        total_price = price * quantity
        return jsonify({"total_price": total_price})
    else:
        return jsonify({"error": "no payload provided"}), 400

if __name__ == '__main__':
    app.run(debug=True)
