from flask import Flask, request, jsonify
import json

app = Flask(__name__)

def calculate_price(data):
    # This is a placeholder function to simulate price calculation
    # In real use, you would implement your own logic here
    return sum(item['quantity'] * item['price'] for item in data)

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        data = request.json  # Deserialize JSON data from the POST request
        price = calculate_price(data)
        return jsonify({'price': price})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
