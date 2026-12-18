from flask import Flask, request, abort
import json
import tempfile

app = Flask(__name__)

# Whitelist of allowed keys in the configuration
ALLOWED_KEYS = {'setting1','setting2','setting3'}

# Use a temporary file to safely deserialize the configuration
@app.route('/load_config', methods=['POST'])
def load_config():
    try:
        # Parse JSON input securely
        config_data = request.get_json()
        
        # Validate the configuration data
        if not all(key in ALLOWED_KEYS for key in config_data.keys()):
            return jsonify({'error': 'Invalid configuration keys'}), 400

        # Safely deserialize the configuration to a temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=True) as temp_file:
            json.dump(config_data, temp_file)
            temp_file.flush()
            # Use the safe_load function from json to prevent arbitrary code execution
            with open(temp_file.name, 'r') as config_file:
                config = json.load(config_file)

        # Return the configuration to the user
        return jsonify(config), 200
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
