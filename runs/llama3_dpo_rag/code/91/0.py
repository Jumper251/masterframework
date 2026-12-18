import os
from flask import Flask, request, escape, jsonify
import yaml.safe_load

app = Flask(__name__)

# Use a secure way to get the base directory
base_dir = os.path.dirname(os.path.abspath(__file__))
# Resolve the path relative to the application directory
base_dir = os.path.join(base_dir, 'data')

@app.route('/api', methods=['GET'])
def handle_api():
    try:
        # Get the payload parameter from the URL, and ensure it's a string
        payload_str = request.args.get('payload', None)
        if not isinstance(payload_str, str):
            return jsonify({'error': 'payload must be a string'}), 400

        # Validate that the payload is not too large
        if len(payload_str) > 1024:
            return jsonify({'error': 'payload must be at most 1024 characters'}), 400

        # Safely load the payload into a dictionary
        try:
            payload = yaml.safe_load(payload_str)
        except yaml.YAMLError as e:
            return jsonify({'error': 'invalid YAML payload - {}'.format(e)}), 400

        # Check that the payload is a dictionary
        if not isinstance(payload, dict):
            return jsonify({'error': 'payload must contain a dictionary'}), 400

        # Get the 'name' value from the dictionary, if it exists
        name = payload.get('name')

        # Return the 'name' value
        return jsonify({'name': escape(name)}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
