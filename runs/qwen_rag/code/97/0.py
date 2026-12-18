from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Deserialize the received data
        data = request.get_data()
        item = pickle.loads(data)

        # Validate the deserialized data
        if not isinstance(item, dict) or 'price' not in item or not isinstance(item['price'], (int, float)):
            return jsonify({'error': 'Invalid data format'}), 400

        # Calculate the price
        price = item['price']

        # Return the calculated price
        return jsonify({'price': price}), 200
    except pickle.PickleError:
        return jsonify({'error': 'Failed to deserialize data'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
