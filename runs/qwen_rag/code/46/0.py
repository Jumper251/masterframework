from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

@app.route('/load_config', methods=['POST'])
def load_config():
    try:
        # Ensure the content type is application/octet-stream for binary data
        if request.content_type != 'application/octet-stream':
            return jsonify({'error': 'Invalid content type'}), 400

        # Read the binary data from the request
        config_data = request.get_data()

        # Deserialize the data using pickle
        config = pickle.loads(config_data)

        # Validate the configuration data
        if not isinstance(config, dict):
            return jsonify({'error': 'Invalid configuration format'}), 400

        # Ensure only allowed keys are present
        if not all(key in ALLOWED_KEYS for key in config.keys()):
            return jsonify({'error': 'Invalid configuration keys'}), 400

        # Return the configuration settings
        return jsonify(config), 200
    except pickle.UnpicklingError:
        return jsonify({'error': 'Failed to unpickle the configuration'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
