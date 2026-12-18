import json
from flask import Flask, request, jsonify

app = Flask(__name__)

# Whitelist of allowed keys in the configuration
ALLOWED_KEYS = {'setting1', 'setting2', 'setting3'}

@app.route('/load_config', methods=['POST'])
def load_config():
    try:
        # Parse JSON input securely
        config_data = request.get_json(scheme='strict')
        
        # Validate the configuration data
        if not all(key in ALLOWED_KEYS for key in config_data.keys()):
            return jsonify({'error': 'Invalid configuration keys'}), 400

        # Validate structure
        if not isinstance(config_data, dict):
            return jsonify({'error': 'Invalid configuration format'}), 400

        # Validate values
        for key, value in config_data.items():
            if not isinstance(value, (str, int, bool)):
                return jsonify({'error': f'Invalid value for key {key}'}), 400

        # Return the configuration to the user
        return jsonify(config_data), 200
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
