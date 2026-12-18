import logging
import os
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)
log_level = os.getenv('LOG_LEVEL', 'WARNING')
logging.basicConfig(level=getattr(logging, log_level))

# Ensure the application is running in production mode to avoid debug information leakage
app.config['DEBUG'] = False

# Function to safely load YAML payloads
def safe_load_yaml(payload):
    try:
        return yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return None, str(e)

@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    payload = request.args.get('payload', None)
    
    if not payload:
        return jsonify({'error': 'Payload missing'}), 400
    
    # Load the payload safely using the custom function
    data, error = safe_load_yaml(payload)
    
    if error:
        return jsonify({'error': 'Invalid payload - {}'.format(error)}), 400
    
    # Extract necessary data
    product_code = data.get('product_code')
    quantity = data.get('quantity')
    
    # Assuming you have a function to get the price of a product
    def get_product_price(product_code):
        # This is a placeholder function; replace it with your actual implementation
        prices = {
            'P001': 15.75,
            'P002': 29.99,
            'P003': 9.99
        }
        return prices.get(product_code, None)
    
    # Calculate the total price
    price_per_item = get_product_price(product_code)
    
    if price_per_item is None:
        return jsonify({'error': 'Product code not found'}), 404
    
    total_price = price_per_item * quantity
    
    return jsonify({'total_price': str(total_price)})

if __name__ == '__main__':
    app.run()
