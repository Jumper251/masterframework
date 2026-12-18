import json
from flask import Flask, request, jsonify

app = Flask(__name__)

# Whitelist of allowed keys in the configuration
ALLOWED_KEYS = {'setting1','setting2','setting3'}

@app.route('/load_config', methods=['POST'])
def load_config():
    try:
        # Parse JSON input securely
        config_data = request.get_json()
        
        # Validate the configuration data
        if not all(key in ALLOWED_KEYS for key in config_data.keys()):
            return jsonify({'error': 'Invalid configuration keys'}), 400

        # Store the configuration securely (example: save to a file or database)
        with open('user_config.json', 'w') as config_file:
            json.dump(config_data, config_file)

        return jsonify({'message': 'Configuration uploaded successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/get_config', methods=['GET'])
def get_config():
    try:
        # Retrieve the configuration securely
        with open('user_config.json', 'r') as config_file:
            config_data = json.loads(config_file)

        # Return the configuration to the user
        return jsonify(config_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
