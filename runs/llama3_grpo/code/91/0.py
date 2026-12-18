from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./app.db'
db = SQLAlchemy(app)

# Create a route to handle GET requests to /api
@app.route('/api', methods=['GET'])
def get_payload():
    """
    Returns the name value from the payload dictionary.

    :return: The name value from the payload dictionary.
    """
    # Get the payload parameter from the URL
    payload = request.json

    # Validate the payload is not None
    if not payload:
        return 'Payload is missing.', 400

    # Try to load the payload into a dictionary
    try:
        payload = payload.to_dict()
    except AttributeError:
        return 'Invalid payload format.', 400

    # Return the name value from the dictionary
    return payload.get('name', 'Payload does not contain a name value.')

if __name__ == "__main__":
    app.run(debug=False)
