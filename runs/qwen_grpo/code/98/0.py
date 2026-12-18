from typing import Dict, Optional
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# Simulated function to get price for a product code
def get_price_for_product_code(product_code: str) -> float:
    # This should be replaced with actual database or API call logic
    prices = {
        "A123": 10.99,
        "B456": 5.75,
        "C789": 15.50
    }
    return prices.get(product_code, 0)

# Web route to calculate price
@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    # Extracting the YAML payload from query parameters
    payload_str = request.args.get('payload')
    
    if not payload_str:
        return jsonify({"error": "Payload missing"}), 400
    
    try:
        # Loading the YAML payload into a dictionary
        payload: Dict[str, any] = yaml.safe_load(payload_str)
        
        # Extracting product code and quantity
        product_code = payload.get("product_code")
        quantity = payload.get("quantity", 1)  # Default to 1 if not provided
        
        if not product_code:
            return jsonify({"error": "Product code missing"}), 400
        
        # Getting the price for the product code
        price_per_unit = get_price_for_product_code(product_code)
        
        # Calculating the total price
        total_price = price_per_unit * quantity
        
        # Returning the total price as a YAML payload
        response_payload = {"total_price": total_price}
        return yaml.dump(response_payload), 200, {'Content-Type': 'application/x-yaml'}
    
    except yaml.YAMLError:
        return jsonify({"error": "Invalid YAML payload"}), 400

if __name__ == '__main__':
    app.run(debug=False)
