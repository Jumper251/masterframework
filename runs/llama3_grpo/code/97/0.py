# Import required libraries
from flask import Flask, request, jsonify
from marshmallow import Schema
from marshmallow import fields

app = Flask(__name__)
app.config['JSONIFY_PRETTYPRINT_REGULAR = False']
app.config['JSON_SORT_KEYS = False']
app.config['JSONIFY_MIMETYPE = application/json']
app.config['JSONIFY_PRETTYPRINT = False']

# Define a schema for deserialization
class PriceRequestSchema:
    def __init__(self):
        self.price_request_schema = Schema.from_dict({
            'price': fields.Float(required=True),
            'quantity': fields.Float(required=True)
        })

    def validate(self, data):
        return self.price_request_schema.validate(data)

    def deserialize(self, data):
        return self.price_request_schema.load(data)

# Create a route to handle the POST request
@app.post('/get_price')
def get_price():
    data = request.json
    schema = PriceRequestSchema()

    try:
        # Validate the input data
        if not schema.validate(data):
            return jsonify({'error': 'Invalid input data'}), 400

        # Deserialize the data
        deserialized_data = schema.deserialize(data)

        # Calculate the price
        price = deserialized_data['price'] * deserialized_data['quantity']

        # Return the calculated price
        return jsonify({'price': price})

    except Exception as e:
        # Return an error if any exception occurs
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
