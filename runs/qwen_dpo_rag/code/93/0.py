from flask import Flask, request, jsonify
import yaml
import os

app = Flask(__name__)

@app.route('/api/process_payload', methods=['POST'])
def process_payload():
    # Check if 'payload' parameter is present
    payload = request.form.get('payload', None)
    if payload is None:
        return jsonify({'error': 'Missing payload parameter'}), 400

    # Validate that the payload is a string
    if not isinstance(payload, str):
        return jsonify({'error': 'Payload must be a string'}), 400

    # Validate that the payload is not too large
    if len(payload) > 1024:
        return jsonify({'error': 'Payload must be at most 1024 characters'}), 400

    try:
        # Safely load the YAML payload
        safe_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return jsonify({'error': f'Invalid YAML payload - {str(e)}'}), 400

    # Check if the deserialized payload is a dictionary
    if not isinstance(safe_payload, dict):
        return jsonify({'error': 'Payload must contain a dictionary'}), 400

    # Check if the 'type' field is present and is 'Create'
    if safe_payload.get('type') == 'Create':
        return jsonify({'error': 'Type "Create" is not allowed'}), 400

    # Process the payload as needed
    # ...

    return jsonify({'message': 'Payload processed successfully'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
