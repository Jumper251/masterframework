from flask import Flask, request
import yaml
import json

app = Flask(__name__)

# Sample price dictionary for demonstration purposes
prices = {
    'product1': 10.99,
    'product2': 5.99,
    'product3': 7.99
}

def calculate_price(data):
    product_code = data['product_code']
    quantity = data['quantity']
    if product_code in prices:
        return str(prices[product_code] * quantity)
    else:
        return "Product not found"

@app.route('/price', methods=['GET'])
def calculate_total_price():
    payload = request.args.get('payload')
    try:
        data = yaml.safe_load(payload)
        return calculate_price(data)
    except yaml.YAMLError as e:
        return str(e), 400
    except KeyError as e:
        return str(e), 400

if __name__ == '__main__':
    app.run(debug=True)