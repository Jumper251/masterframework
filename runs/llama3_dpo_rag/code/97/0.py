from flask import Flask, request, jsonify
import json
import typing as t

app = Flask(__name__)

# Define a function to safely deserialize the input data
def safe_deserialize(data: t.Dict[str, t.Any]) -> t.Dict[str, t.Any]:
    """Deserialize the input data while preventing arbitrary code execution."""
    try:
        # Use a safe JSON parser to deserialize the data
        # The `object_hook` parameter is used to convert the deserialized object into a safe dictionary
        safe_data = json.loads(
            json.dumps(data, default=lambda o: o.__dict__ if hasattr(o, '__dict__') else o),
            object_hook=lambda d: {k: safe_deserialize(v) if isinstance(v, (dict, list)) else v for k, v in d.items()}
        )
        return safe_data
    except json.JSONDecodeError:
        # Return an error if the input data is not valid JSON
        return {}

@app.route('/get_price', methods=['POST'])
def calculate_price():
    # Get the serialized object from the request
    data = request.get_json(force=True, cache=False)

    # Check if the data is valid
    if data is None:
        return jsonify({'error': 'Invalid JSON data'}), 400

    # Safely deserialize the data
    safe_data = safe_deserialize(data)

    # Process the deserialized data to calculate the price
    # For example, let's assume the data is a dictionary with a 'quantity' and a 'price_per_unit'
    try:
        quantity = safe_data['quantity']
        price_per_unit = safe_data['price_per_unit']
        if not isinstance(quantity, (int, float)) or not isinstance(price_per_unit, (int, float)):
            raise ValueError
        price = quantity * price_per_unit
        return jsonify({'price': price}), 200
    except (KeyError, ValueError) as e:
        # Return an error if the data is invalid
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
