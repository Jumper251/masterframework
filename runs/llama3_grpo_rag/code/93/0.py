from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/api/check', methods=['POST'])
def check_payload():
    payload = request.form.get('payload', None)
    if not payload:
        return jsonify({'error': 'Payload is missing'}), 400

    try:
        # Parse the YAML payload
        data = yaml.safe_load(payload)
        if data['type'] == 'Create':
            return jsonify({'error': 'Invalid payload type'}), 400
        else:
            # Process the payload
            return jsonify({'message': 'Payload is valid'}), 200
    except yaml.JSONDecodeError:
        return jsonify({'error': 'Invalid YAML format'}), 400

if __name__ == '__main__':
    app.run(debug=False)
