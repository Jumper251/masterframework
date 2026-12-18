from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/api/check_payload', methods=['GET'])
def check_payload():
    payload = request.args.get('payload', None)
    if payload is None:
        return jsonify({'error': 'Payload parameter is missing'}), 400
    
    try:
        parsed_payload = yaml.safe_load(payload)
    except yaml.YAMLError:
        return jsonify({'error': 'Invalid YAML payload'}), 400
    
    if parsed_payload.get('type') == 'Create':
        return jsonify({'error': 'Operation not supported'}), 405
    
    return jsonify({'message': 'Payload is valid and operation is supported'}), 200

if __name__ == '__main__':
    app.run(port=5000)
