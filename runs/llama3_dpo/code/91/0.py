# Import the required Flask library
from flask import Flask, request, jsonify

# Create a new instance of the Flask class
app = Flask(__name__)

# Define a route for the /api endpoint
@app.route('/api', methods=['GET'])
def get_api():
    # Get the payload from the URL query parameters
    payload = request.args

    # Check if the payload is not empty
    if not payload:
        return jsonify({'error': 'No payload provided'}), 400

    # Load the payload into a dictionary
    try:
        payload_dict = dict(payload)
    except Exception as e:
        return jsonify({'error': 'Invalid payload'}), 400

    # Return the 'name' value from the dictionary
    return jsonify({'name': payload_dict.get('name', 'Not found')})

# Run the application if this script is executed directly
if __name__ == '__main__':
    app.run(debug=False)
