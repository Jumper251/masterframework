from flask import Flask, request, jsonify
import json
from itsdangerous import Serializer, BadSignature

app = Flask(__name__)
SECRET_KEY = os.urandom(32)  # Ensure this is kept secret and constant

# Example of a safe serializer
serializer = Serializer(SECRET_KEY)

class SafeObject:
    def __init__(self, price):
        self.price = price

    def calculate_price(self):
        # Ensure price is a positive number
        if self.price <= 0:
            raise ValueError("Price must be positive")
        return self.price

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Deserialize the data using a secure method
        data = request.get_data()
        try:
            safe_object = serializer.loads(data, object_hook=lambda d: SafeObject(**d))
        except BadSignature:
            return jsonify({'error': 'Invalid signature'}), 400

        # Calculate the price safely
        price = safe_object.calculate_price()
        return jsonify({'price': price}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
