from flask import Flask, request, jsonify
import json
import io
import binascii

app = Flask(__name__)

class PriceCalculator:
    def __init__(self, price_data):
        self.price_data = price_data

    def calculate_price(self):
        # Simulate complex calculation based on price_data
        total_price = sum(item['price'] * item['quantity'] for item in self.price_data)
        return total_price

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Receive serialized data from POST request
        serialized_data = request.data
        
        # Deserialize the data safely
        data = json.loads(serialized_data.decode('utf-8'))
        
        # Create a PriceCalculator instance with the deserialized data
        calculator = PriceCalculator(data)
        
        # Calculate the price
        price = calculator.calculate_price()
        
        return jsonify({'price': price})
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON data'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
