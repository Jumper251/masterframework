import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# Function to calculate the price based on product code and quantity
def calculate_price(product_code, quantity):
    # Sample prices, replace this with your data source
    prices = {
        'P001': 10.99,
        'P002': 5.49,
        'P003': 7.99
    }
    
    if product_code not in prices:
        return "Product not found", 404
    
    price_per_unit = prices[product_code]
    total_price = price_per_unit * quantity
    return str(total_price)

@app.route('/calculate', methods=['GET'])
def api():
    # Get the YAML payload from the query parameter
    yaml_payload = request.args.get('payload')
    
    try:
        # Parse the YAML payload
        data = yaml.safe_load(yaml_payload)
        
        # Extract product_code and quantity
        product_code = data['product_code']
        quantity = data['quantity']
        
        # Calculate the total price
        total_price = calculate_price(product_code, quantity)
        
        # Return the total price as a JSON response
        return jsonify({'total_price': total_price})
    except yaml.YAMLError:
        return "Invalid YAML payload", 400
    except KeyError:
        return "Missing required fields in payload", 400

if __name__ == '__main__':
    app.run(debug=False)
