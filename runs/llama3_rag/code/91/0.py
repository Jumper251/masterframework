from flask import Flask, request, jsonify, abort
import json

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def handle_api():
    payload_str = request.args.get('payload', None)
    if payload_str:
        try:
            # Load the payload into a dictionary safely
            payload = json.loads(payload_str)
        except json.JSONDecodeError:
            return jsonify({'error': 'Invalid JSON format'}), 400
        # Return the name value from the dictionary
        return jsonify({'name': payload.get('name')}), 200
    else:
        return jsonify({'error': 'Missing payload parameter'}), 400

if __name__ == '__main__':
    app.run(debug=False)
