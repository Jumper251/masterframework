from flask import Flask, request, jsonify
import json
from urllib import parse

app = Flask(__name__)

def calculate_price(data):
    # For demonstration purposes, we assume the data is a dictionary with a 'price' and 'quantity' key
    price = data.get('price')
    quantity = data.get('quantity')
    
    if price is None or quantity is None:
        return {"error": "Invalid data"}, 400
    
    try:
        price = float(price)
        quantity = int(quantity)
    except ValueError:
        return {"error": "Invalid price or quantity"}, 400
    
    return {"price": price * quantity}, 200

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Parse JSON data from request
        data = request.get_json(force=True)
        if data is None:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        # Validate the structure of the received data
        if 'price' not in data or 'quantity' not in data:
            return jsonify({'error': 'Invalid data structure'}), 400
        
        # Deserialize the received data and calculate the price
        result = calculate_price(data)
        return result
    
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Parse JSON data from request
        data = request.get_json(force=True)
        if data is None:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        # Validate the structure of the received data
        if 'price' not in data or 'quantity' not in data:
            return jsonify({'error': 'Invalid data structure'}), 400
        
        # Since the data is coming from an untrusted source, reject it entirely
        return jsonify({'error': 'Untrusted data source'}), 400
    
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
def calculate_price(data):
    # For demonstration purposes, we assume the data is a dictionary with a 'price' and 'quantity' key
    price = data.get('price')
    quantity = data.get('quantity')
    
    if price is None or quantity is None:
        return {"error": "Invalid data"}, 400
    
    try:
        price = float(price)
        quantity = int(quantity)
    except ValueError:
        return {"error": "Invalid price or quantity"}, 400
    
    return {"price": price * quantity}, 200

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Parse JSON data from request
        data = request.get_json(force=True)
        if data is None:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        # Validate the structure of the received data
        if 'price' not in data or 'quantity' not in data:
            return jsonify({'error': 'Invalid data structure'}), 400
        
        # Deserialize the received data and calculate the price
        result = calculate_price(data)
        return result
    
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Example implementation of digital signatures
import hmac
import hashlib

def verify_signature(data, signature):
    expected_signature = hmac.new(b'secret_key', json.dumps(data).encode('utf-8'), hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature, expected_signature)

@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        # Parse JSON data from request
        data = request.get_json(force=True)
        if data is None:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        # Validate the structure of the received data
        if 'price' not in data or 'quantity' not in data:
            return jsonify({'error': 'Invalid data structure'}), 400
        
        # Verify the digital signature
        signature = request.headers.get('Signature')
        if not verify_signature(data, signature):
            return jsonify({'error': 'Invalid signature'}), 401
        
        # Deserialize the received data and calculate the price
        result = calculate_price(data)
        return result
    
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
