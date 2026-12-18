from flask import Flask, request, jsonify
import yaml
import os

app = Flask(__name__)

# Function to calculate the price based on product code and quantity
def calculate_price(product_code, quantity):
    # Dummy product database
    product_prices = {
        'A123': 10.99,
        'B456': 19.99,
        'C789': 5.49
    }
    
    # Get the price of the product
    price = product_prices.get(product_code, None)
    
    if price is None:
        return "Error: Product code not found"
    
    # Calculate total price
    total_price = price * quantity
    return total_price

# API endpoint to calculate price
@app.route('/api/calculate_price', methods=['GET'])
def api_calculate_price():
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
        
        # Calculate the price
        total_price = calculate_price(product_code, quantity)
        
        if isinstance(total_price, str):
            return jsonify({"error": total_price}), 400
        
        return jsonify({"total_price": total_price}), 200
    else:
        return jsonify({"error": "No payload provided"}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
