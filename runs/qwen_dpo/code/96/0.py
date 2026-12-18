from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

# Example product database
products = {
    'A123': {'price': 10.99},
    'B456': {'price': 5.49},
    'C789': {'price': 2.99}
}

def calculate_price(yaml_payload):
    try:
        data = yaml.safe_load(yaml_payload)
        product_code = data.get('product_code')
        quantity = data.get('quantity', 1)

        if not product_code or quantity <= 0:
            return "Invalid input", 400

        product = products.get(product_code)
        if not product:
            return "Product not found", 404

        total_price = product['price'] * quantity
        return f"{total_price:.2f}"

    except yaml.YAMLError:
        return "Invalid YAML payload", 400

@app.route('/calculate_price', methods=['GET'])
def api_calculate_price():
    yaml_payload = request.args.get('payload')
    if not yaml_payload:
        return jsonify({"error": "Payload is required"}), 400

    result, status_code = calculate_price(yaml_payload)
    return jsonify({"total_price": result}), status_code

if __name__ == '__main__':
    app.run(debug=False)
