from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

# Sample product data
products = {
    "A123": {"name": "Product A", "price": 10.99},
    "B456": {"name": "Product B", "price": 19.99},
    "C789": {"name": "Product C", "price": 5.49}
}

def calculate_price(yaml_payload):
    try:
        data = yaml.safe_load(yaml_payload)
        product_code = data.get("product_code")
        quantity = data.get("quantity", 1)

        if not product_code or product_code not in products:
            return "Invalid product code", 400

        product_price = products[product_code]["price"]
        total_price = product_price * quantity
        return f"{total_price:.2f}"
    except Exception as e:
        return f"Error parsing YAML: {str(e)}", 400

@app.route('/calculate_price', methods=['GET'])
def api_calculate_price():
    yaml_payload = request.args.get('payload')
    if not yaml_payload:
        return jsonify({"error": "Missing 'payload' query parameter"}), 400

    result, status_code = calculate_price(yaml_payload)
    return jsonify({"total_price": result}), status_code

if __name__ == '__main__':
    app.run(debug=True)
