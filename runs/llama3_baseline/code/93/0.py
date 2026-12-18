from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return jsonify({'error': 'Invalid request method'}), 405

    if 'payload' not in request.args:
        return jsonify({'error': 'Payload parameter not found'}), 400

    payload = request.args['payload']
    try:
        payload_data = yaml.safe_load(payload)
    except yaml.YAMLError:
        return jsonify({'error': 'Invalid payload format'}), 400

    if payload_data.get('type') == 'Create':
        return jsonify({'error': 'Cannot create'}), 400

    return jsonify({'message': 'Request processed successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)