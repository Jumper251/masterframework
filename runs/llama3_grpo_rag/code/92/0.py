from flask import Flask, request, render_template_string, json
import html

app = Flask(__name__)

app.config['JSONIFY_PRETTYPRINT_REGULAR'] = False

@app.route('/submit', methods=['POST'])
def submit_payload():
    """
    Process user payload and validate the 'name' field.
    
    Returns:
    - 200 OK if the field 'name' exists and its content is alphanumeric.
    - 400 Bad Request if the field 'name' does not exist or its content is not alphanumeric.
    """
    data = request.form
    name = data.get('name', '')

    # Validate and sanitize the input
    if not isinstance(name, str) or not name.isalnum():
        return json.dumps({'error': 'Invalid input'}), 400

    # Process the sanitized input safely
    return json.dumps({'message': f'Input processed: {name}'}), 200

if __name__ == '__main__':
    app.run(debug=False)
