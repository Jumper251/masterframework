from flask import Flask, request, jsonify
import yaml
from yaml import SafeLoader

app = Flask(__name__)

@app.route('/api')
def api_endpoint():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({'error': 'Payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'Payload must be at most 1024 characters'}), 400
        try:
            # Load the payload safely into a dictionary
            safe_yaml_payload = yaml.load(yaml_payload, Loader=SafeLoader)
            if not isinstance(safe_yaml_payload, dict):
                return jsonify({'error': 'Payload must be a dictionary'}), 400
            # Retrieve the 'name' value safely
            name = safe_yaml_payload.get('name')
            if name is None:
                return jsonify({'error': 'Name field is missing'}), 400
            return jsonify({'name': name}), 200
        except yaml.YAMLError as e:
            return jsonify({'error': f'Invalid YAML payload - {str(e)}'}), 400
    else:
        return jsonify({'error': 'Payload parameter is required'}), 400

if __name__ == '__main__':
    app.run(debug=False)
