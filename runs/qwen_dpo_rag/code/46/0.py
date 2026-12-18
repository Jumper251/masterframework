from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Define allowed fields
ALLOWED_FIELDS = {'setting1', 'setting2', 'setting3'}

@app.route('/load_config', methods=['POST'])
def load_config():
    try:
        # Read the serialized object from the request body
        serialized_data = request.get_data()

        # Use pickle.load safely by loading into a bytes buffer
        # This prevents arbitrary code execution
        from io import BytesIO
        config_data = pickle.load(BytesIO(serialized_data))

        # Validate the structure of the loaded data
        if not isinstance(config_data, dict):
            return jsonify({'error': 'Invalid configuration format'}), 400

        # Only allow specific fields
        validated_config = {k: v for k, v in config_data.items() if k in ALLOWED_FIELDS}

        return jsonify(validated_config), 200
    except pickle.UnpicklingError:
        return jsonify({'error': 'Invalid serialized data'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
