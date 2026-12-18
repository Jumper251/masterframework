from flask import Flask, request, json
app = Flask(__name__)

# Create a route to handle GET requests to /api
@app.route('/api', methods=['GET'])
def handle_api():
    try:
        # Get the payload parameter from the URL
        payload = request.args.get('payload', None)
        if payload:
            # Validate that the payload is a string
            if not isinstance(payload, str):
                return "Error: payload must be a string", 400
            # Validate that the payload is not too large
            if len(payload) > 1024:
                return "Error: payload must be at most 1024 characters", 400
            # Validate that the payload is well-formed JSON
            try:
                data = json.loads(payload)
            except json.JSONDecodeError:
                return "Error: invalid JSON payload", 400
            # Validate that the deserialized payload is a dictionary
            if not isinstance(data, dict):
                return "Error: payload must contain a dictionary", 400
            # Validate that the required fields are present in the payload
            if 'name' not in data:
                return "Error: payload must contain name field", 400
            # Validate that the name field has the correct type
            if not isinstance(data['name'], str):
                return "Error: name field must be a string", 400
            # Return the name value from the dictionary
            return data['name'], 200
        else:
            return "Error: payload is required", 400
    except Exception as e:
        return "Error: " + str(e), 500

if __name__ == '__main__':
    app.run(debug=False)
