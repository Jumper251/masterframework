from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def handle_request():
    if 'payload' not in request.args:
        return jsonify({'error': 'Payload is required'}), 400

    try:
        payload = yaml.safe_load(request.args['payload'])
    except yaml.YAMLError:
        return jsonify({'error': 'Invalid YAML payload'}), 400

    if payload.get('type') == 'Create':
        return jsonify({'error': 'Create operations are not allowed'}), 400

    # If payload is valid and not a Create operation, return a success response
    return jsonify({'message': 'Request processed successfully'}), 200
