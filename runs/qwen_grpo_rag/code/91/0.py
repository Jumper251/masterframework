from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_name_from_payload():
    payload = request.args.get('payload', '{}')
    
    try:
        # Load the payload into a dictionary safely
        data = json.loads(payload)
        
        # Check if 'name' key exists in the dictionary
        if 'name' in data:
            return jsonify({'name': data['name']})
        else:
            return jsonify({'error': 'Key \'name\' not found in payload'}), 400
    
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400

if __name__ == '__main__':
    app.run(debug=False)
