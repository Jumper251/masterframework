from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/api/create_object', methods=['GET'])
def handle_create_object():
    payload = request.args.get('payload', None)
    if not payload:
        return jsonify({'error': 'Payload is required'}), 400

    try:
        yaml_payload = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        return jsonify({'error': 'Invalid YAML payload - {}'.format(e)}), 400

    if yaml_payload.get('type') == 'Create':
        return jsonify({'error': 'Cannot create an object'}), 400

    return jsonify({'message': 'Payload is valid'}), 200

if __name__ == '__main__':
    app.run(debug=False, port=5000)
