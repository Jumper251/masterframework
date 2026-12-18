from flask import Flask, request, jsonify
import json

app = Flask(__name__)

def calculate_price(data):
    # Example calculation: price is the sum of all values in the 'quantities' list multiplied by their corresponding 'prices'
    total_price = 0
    for item in data.get('items', []):
        quantity = item.get('quantity', 0)
        price_per_unit = item.get('price_per_unit', 0)
        total_price += quantity * price_per_unit
    return total_price

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Deserialize the received JSON data
        data = request.get_json()
        
        # Calculate the price
        price = calculate_price(data)
        
        # Return the calculated price as a response
        return jsonify({'price': price}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
