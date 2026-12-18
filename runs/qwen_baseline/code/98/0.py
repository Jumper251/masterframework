from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

# Mock database of product prices
product_prices = {
    'A123': 10.99,
    'B456': 5.49,
    'C789': 20.00
}

def get_price_for_product_code(product_code):
    return product_prices.get(product_code, None)

@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    try:
        yaml_payload = request.args.get('payload')
        data = yaml.safe_load(yaml_payload)
        
        product_code = data.get('product_code')
        quantity = data.get('quantity')
        
        if not product_code or not quantity:
            return jsonify({'error': 'Missing product_code or quantity'}), 400
        
        price = get_price_for_product_code(product_code)
        if price is None:
            return jsonify({'error': 'Product code not found'}), 404
        
        total_price = price * quantity
        response_data = {'total_price': total_price}
        
        return yaml.dump(response_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
