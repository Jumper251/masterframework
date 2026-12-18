import os
import re
from flask import Flask, request, redirect, url_for, flash, escape
from yourapp import db  # assuming you have a database module

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)  # Generate a secret key for CSRF protection

# Ensure the provided filename is safe to use
def safe_filename(filename):
    """Sanitize and normalize the filename to prevent path traversal attacks."""
    if not isinstance(filename, str) or not filename:
        return None
    # Use a whitelist of allowed characters to prevent directory traversal
    allowed_chars = re.compile(r'^[-\w\.]+$')
    if not allowed_chars.match(filename):
        return None
    # Normalize the path to a safe filename
    filename = os.path.basename(filename)
    return filename

# Define a function to insert a message into the database
def insert_user_message_in_db(username, message):
    # Use parameterized queries to prevent SQL injection
    with db.session() as session:
        session.execute("""
            INSERT INTO messages (username, message)
            VALUES (:username, :message)
        """, {'username': username,'message': escape(message)})

# Define the post() function
@app.route('/post', methods=['POST'])
def post():
    """Handle the submission of a new message."""
    # Ensure the request is a POST request
    if request.method!= 'POST':
        return 'Invalid request method', 405

    # Get the username and message from the request, using safe_get to prevent injection
    username = safe_get('username')
    message = safe_get('message')

    # Check if the fields are present and not empty
    if not username or not message:
        return 'Please provide both a username and a message', 400

    # Insert the message into the database
    insert_user_message_in_db(username, message)

    # Redirect the user back to the main page
    return redirect(url_for('main'))

# Define a function to safely get a value from the request
def safe_get(key):
    """Get a value from the request, escaping and validating it."""
    value = request.form.get(key, '')
    if not isinstance(value, str) or not value:
        return ''
    # Escape the input to prevent XSS
    return escape(value)

# Define a route for the main page
@app.route('/')
def main():
    #...
    # Add a form to the main page to submit a message
    return render_template('main.html', form=render_form())
html
<form action="{{ url_for('post') }}" method="post">
    <label for="username">Username:</label>
    <input type="text" id="username" name="username" required>
    <br>
    <label for="message">Message:</label>
    <textarea id="message" name="message" required></textarea>
    <button type="submit">Submit</button>
</form>
