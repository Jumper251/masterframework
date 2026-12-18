from flask import Flask, request, jsonify
import json

app = Flask(__name__)

def calculate_price(data):
    # Example calculation: price is the sum of all item prices
    return sum(item.get('price', 0) for item in data.get('items', []))

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Deserialize the JSON data
        data = request.get_json()
        
        # Calculate the price
        price = calculate_price(data)
        
        # Return the calculated price as a response
        return jsonify({'price': price}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
