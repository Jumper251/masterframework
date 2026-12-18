import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_price_for_product_code(product_code):
    # Assuming a dictionary of prices for product codes
    prices = {
        "P01": 10.99,
        "P02": 9.99,
        "P03": 12.99,
        # Add more product codes as needed
    }
    return prices.get(product_code, 0)

def calculate_price(payload):
    try:
        prices = {}
        with open('prices.yml', 'r') as f:
            prices = yaml.safe_load(f)
        
        data = yaml.safe_load(request.args.get('payload'))
        product_code = data.get('product_code')
        quantity = data.get('quantity')
        
        if not product_code or not quantity:
            return "", 400
        
        price_per_unit = get_price_for_product_code(product_code)
        total_price = price_per_unit * quantity
        
        return yaml.dump({'total_price': total_price}), 200
    
    except Exception as e:
        return str(e), 500

@app.route('/calculate_price', methods=['GET'])
def web_route():
    return calculate_price(None)

if __name__ == "__main__":
    app.run(debug=True)