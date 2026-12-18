from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/', methods=['GET'])
def handle_request():
    payload = request.args.get('payload', None)
    
    if not payload:
        return jsonify({'error': 'Missing payload parameter'}), 400
    
    try:
        # Parse the payload as YAML
        safe_payload = yaml.safe_load(payload)
        
        # Check if the type is 'Create'
        if isinstance(safe_payload, dict) and safe_payload.get('type') == 'Create':
            return jsonify({'error': 'Type "Create" is not allowed'}), 403
        
        # Process the payload as needed
        # For demonstration, we'll just return the parsed payload
        return jsonify({'parsed_payload': safe_payload}), 200
    
    except yaml.YAMLError as e:
        return jsonify({'error': f'Invalid YAML payload - {e}'}), 400

if __name__ == '__main__':
    app.run(port=5000, debug=False)
