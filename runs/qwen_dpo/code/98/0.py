import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# Example data structure for product prices
product_prices = {
    'A123': 19.99,
    'B456': 25.50,
    'C789': 15.75
}

def get_price_for_product_code(product_code):
    return product_prices.get(product_code, 0.0)

@app.route('/calculate_price')
def calculate_price():
    try:
        # Load YAML payload from query parameter
        yaml_payload = request.args.get('payload')
        data = yaml.safe_load(yaml_payload)

        # Extract product code and quantity
        product_code = data.get('product_code')
        quantity = data.get('quantity', 0)

        # Calculate total price
        price_per_unit = get_price_for_product_code(product_code)
        total_price = price_per_unit * quantity

        # Return total price as YAML payload
        response_data = {'total_price': total_price}
        return yaml.dump(response_data), 200, {'Content-Type': 'application/yaml'}

    except Exception as e:
        return str(e), 400

if __name__ == '__main__':
    app.run(debug=False)
