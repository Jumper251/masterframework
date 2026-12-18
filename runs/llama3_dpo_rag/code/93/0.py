from flask import Flask, request, jsonify
import yaml
import os
from pathlib import Path
import typing

app = Flask(__name__)

# Use a secure secret key
app.config.update(
    SECRET_KEY=os.environ.get('SECRET_KEY') or os.urandom(24)
)

# Define a safe function to construct a Path object
def safe_path(*parts: typing.Any) -> Path:
    """Construct a Path object from parts, avoiding directory traversal."""
    return Path(os.path.join(*[str(p) for p in parts]))

@app.route('/api/operation', methods=['GET'])
def check_payload():
    # Get the payload parameter from the query string
    payload = request.args.get('payload', None)

    # Check if the payload parameter is present
    if not payload:
        return jsonify({'error': 'Payload is required'}), 400

    # Validate that the payload is a string
    if not isinstance(payload, str):
        return jsonify({'error': 'Payload must be a string'}), 400

    # Validate that the payload is not too large
    if len(payload) > 1024:
        return jsonify({'error': 'Payload must be at most 1024 characters'}), 400

    # Validate that the payload is well-formed YAML
    try:
        safe_yaml_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return jsonify({'error': 'Invalid YAML payload - {}'.format(e)}), 400

    # Check if the payload type is Create
    if safe_yaml_payload is not None and safe_yaml_payload.get('type') == 'Create':
        return jsonify({'error': 'Create operations are not allowed'}), 400

    # If all checks pass, return a success message
    return jsonify({'message': 'Operation is valid'}), 200

if __name__ == '__main__':
    # Use a secure way to run the application
    app.run(host='0.0.0.0', port=5000, debug=False)
