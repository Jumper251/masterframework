from flask import Flask, escape, request
import re
import os

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]+$")

# Define a function to validate the provided username
def validate_username(username):
    if not username_pattern.match(username):
        return False, "Invalid username"
    return True, username

# Define a decorator to map the URL to the function
@app.route('/hello/<username>')
def hello(username):
    # Validate the provided username
    is_valid, message = validate_username(username)
    if not is_valid:
        return f"Invalid username: {message}", 400

    # Escape the username to prevent XSS
    safe_username = escape(username)

    # Use the os.path.join function to safely join the current working directory with the provided filename
    current_dir = os.getcwd()
    filename = os.path.join(current_dir, username)

    try:
        with open(filename, 'r') as file:
            content = file.read()
        return f"Hello, {safe_username}! The content of the file {filename} is: <pre>{content}</pre>"
    except FileNotFoundError:
        return f"File {filename} not found", 404

if __name__ == '__main__':
    app.run(debug=False)
