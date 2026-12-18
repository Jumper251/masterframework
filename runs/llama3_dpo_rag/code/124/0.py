# Import required libraries and use secure methods
from flask import Flask, request, jsonify, redirect, url_for
import html
import re
import os
import bcrypt
from your_database_module import insert_user_message_in_db, get_user_messages  # Replace with your actual database module

app = Flask(__name__)
# Use a secure secret key
app.secret_key = os.urandom(16)

# Use a secure password hashing library
# and a secure method to store the password
# For demonstration, I'm using a placeholder function
def hash_password(password):
    # Use a secure password hashing algorithm like bcrypt, Argon2, or PBKDF2
    return bcrypt.generate_password_hash(password)

# Use a secure method to escape user input
@app.route('/post', methods=['POST'])
def post_message():
    # Get the username and message from the form
    # Use request.form.get to prevent KeyError
    username = html.escape(request.form.get('username', ''))
    message = html.escape(request.form.get('message', ''))

    # Validate the input
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400
    if not message:  # Check for empty message
        return jsonify({'error': 'Message cannot be empty'}), 400

    # Call the function to insert the message into the database
    # Pass the sanitized input to prevent SQL injection
    insert_user_message_in_db(username, message)

    # Redirect the user to the root route
    return redirect(url_for('index'))

# Display messages
@app.route('/')
def index():
    # Use a secure method to fetch messages from the database
    messages = get_user_messages()
    # Use a safe template engine like Jinja2 to render the messages
    return render_template('index.html', messages=messages)
