from flask import Flask, request, redirect, url_for
import os
import re
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Assume these functions exist
def insert_user_message_in_db(username, message):
    pass

def get_messages_for_user(username):
    pass

@app.route('/post', methods=['POST'])
def post():
    # Validate and sanitize inputs
    username = request.form.get('username').strip()
    if not re.match(r'^[a-zA-Z0-9_]{1,20}$', username):
        return "Invalid username", 400

    message = request.form.get('message').strip()
    if not message:
        return "Message cannot be empty", 400

    # Insert message into the database
    insert_user_message_in_db(username, message)

    return redirect(url_for('/'))

@app.route('/')
def index():
    # Assume 'username' is obtained securely, e.g., from session
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))

    messages = get_messages_for_user(username)
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
