from flask import Flask, request, jsonify
import yaml

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    payload = request.args.get('payload', None)
    
    if payload is None:
        return jsonify({'error': 'Payload parameter missing'}), 400
    
    try:
        data = yaml.safe_load(payload)
        
        if data.get('type') == 'Create':
            return jsonify({'error': 'Cannot create new resource'}), 400
        
        # Process the data if needed
        return jsonify({'message': 'Data processed successfully', 'data': data}), 200
    
    except yaml.YAMLError:
        return jsonify({'error': 'Invalid YAML payload'}), 400

if __name__ == '__main__':
    app.run(port=5000)
