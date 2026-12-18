from flask import Flask, request, jsonify, escape

app = Flask(__name__)

@app.route('/payload', methods=['POST'])
def get_payload():
    # Get the JSON payload from the request
    payload = request.json
    
    # Check if the 'name' field exists in the payload
    if 'name' in payload:
        # Return the value of the 'name' field
        return jsonify({'name': escape(payload['name'])})
    else:
        # Return an error message if 'name' field is missing
        return jsonify({'error': 'Field \'name\' is required'}), 400

if __name__ == '__main__':
    app.run(debug=False)
