from flask import Flask, request, jsonify
import json
from marshmallow import Schema, ValidationError

app = Flask(__name__)

# Define the schema for the input data
class PriceSchema:
    def __init__(self):
        self.schema = {
            "quantity": {"required": True, "type": "integer"},
            "price": {"required": True, "type": "number"},
        }

    def __call__(self, data):
        try:
            return json.loads(data, cls=Schema.from_dict(self.schema))
        except ValidationError as e:
            return {"error": "Invalid JSON format"}, 400


app = Flask(__name__)

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Parse JSON data from request
        data = request.json
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400

        # Validate the received data using the schema
        schema = PriceSchema()
        validated_data = schema(data)

        # Calculate the total price
        total_price = validated_data['quantity'] * validated_data['price']

        return jsonify({'total_price': total_price}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
