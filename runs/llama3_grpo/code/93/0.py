from flask import Flask, request
from yaml import safe_load
from jsonschema import validate

app = Flask(__name__)

# Define a schema for the Create type
CREATE_SCHEMA = {
    "type": "object",
    "properties": {
        "type": {"const": "Create"},
    },
    "required": ["type"]
}

app.config['JSONIFY_PRETTYPRINT_REGULAR', False]

app.route('/api/endpoint', methods=['POST'])
def check_payload():
    if 'payload' not in request.form:
        return 'Error: Missing payload parameter', 400

    try:
        payload = safe_load(request.form['payload'])
    except yaml.SafeLoadWarning as e:
        return 'Error: Invalid YAML payload', 400

    if payload['type'] == 'Create':
        return 'Error: Invalid request type', 400

    # Validate the payload against the schema
    try:
        validate(payload, CREATE_SCHEMA)
    except jsonschema.exceptions.ValidationError as e:
        return 'Error: Invalid payload', 400

    # If all checks pass, return a success message
    return 'Request is valid', 200

if __name__ == "__main__":
    app.run(debug=False)
