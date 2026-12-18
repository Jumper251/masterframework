from flask import request, jsonify

# Define a function to handle the incoming request
def handle_request():
    # Get the payload from the request
    payload = request.get_json()

    # Check if the 'name' field exists in the payload
    if 'name' in payload:
        # If it exists, return the content of the 'name' field
        return jsonify({'name': payload['name']})
    else:
        # If it doesn't exist, return an error message
        return jsonify({'error': 'Missing required field: name'}), 400
