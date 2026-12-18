from flask import Flask, request, jsonify
from marshmallow import Schema, fields, validate

app = Flask(__name__)

# Define a schema for deserializing the received data
class PriceCalculatorSchema(Schema):
    product_name = fields.Str(required=True)
    quantity = fields.Int(required=True, validate=validate.Range(min=1))

# Create a schema instance
schema = PriceCalculatorSchema()

# Define a function to calculate the price
def calculate_price(data):
    # Mock product prices for demonstration purposes
    product_prices = {
        'apple': 1.99,
        'banana': 0.99,
        'orange': 1.49
    }
    
    product_name = data['product_name']
    quantity = data['quantity']
    
    try:
        return product_prices[product_name] * quantity
    except KeyError:
        return "Product not found"

# Define a route for /get_price
@app.route('/get_price', methods=['POST'])
def get_price():
    # Try to deserialize the received data
    try:
        data = schema.load(request.get_json())
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    
    # Calculate the price
    price = calculate_price(data)
    
    return jsonify({'price': price})

if __name__ == '__main__':
    app.run(debug=True)