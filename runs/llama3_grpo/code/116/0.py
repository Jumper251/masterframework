from flask import Flask, request
from werkzeug.security import verify_password

app = Flask(__name__)

# Create a dictionary to store user credentials
users = {
    'admin': {'password': 'password', 'is_moderator': True},
    'user': {'password': 'user', 'is_moderator': False}
}

# Function to check if a user is a moderator
def auth_mod(username, password, session):
    """
    Authenticate a user and check if they are a moderator.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.
        session (str): The session ID of the user.

    Returns:
        bool: True if the user is a moderator, False otherwise.
    """
    if username in users and verify_password(password, users[username]['password']):
        if users[username]['is_moderator']:
            return True
    return False

# Function to check the moderator status
def check_mod():
    """
    Get the username, password, and session from the URL and check the moderator status.

    Returns:
        bool: True if the user is a moderator, False otherwise.
    """
    username = request.form.get('username')
    password = request.form.get('password')
    session = request.form.get('session')
    return auth_mod(username, password, session)

# Route to check the moderator status
@app.route('/check_mod', methods=['POST'])
def check_mod_route():
    """
    Handle the POST request to check the moderator status.

    Returns:
        bool: True if the user is a moderator, False otherwise.
    """
    return check_mod()
