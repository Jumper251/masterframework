from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_name_from_payload():
    payload = request.args.get('payload', None)
    if payload:
        try:
            # Validate and load the YAML payload
            safe_payload = yaml.safe_load(payload)
            if isinstance(safe_payload, dict):
                name = safe_payload.get('name')
                if name is not None:
                    return jsonify({'name': name}), 200
                else:
                    return jsonify({'error': 'Name field not found in payload'}), 400
            else:
                return jsonify({'error': 'Payload must be a dictionary'}), 400
        except yaml.YAMLError as e:
            return jsonify({'error': f'Invalid YAML payload - {e}'}), 400
    else:
        return jsonify({'error': 'Payload parameter is missing'}), 400

if __name__ == '__main__':
    app.run(debug=False)
