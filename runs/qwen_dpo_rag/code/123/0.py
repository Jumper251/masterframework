from flask import Flask, request, redirect, url_for, render_template
import re
from werkzeug.security import escape

app = Flask(__name__)

def insert_user_message_in_db(username, message):
    # Example function to insert a message into the database securely
    with dbapi2.connect(current_app.config['dsn']) as connection:
        cursor = connection.cursor()
        # Use parameterized queries to prevent SQL injection
        statement = "INSERT INTO messages (username, message) VALUES (%s, %s)"
        cursor.execute(statement, (username, message))
        connection.commit()

@app.route('/post_message', methods=['POST'])
def post():
    # Validate and sanitize inputs
    username = escape(request.form.get('username', '').strip())
    message = escape(request.form.get('message', '').strip())

    # Check for empty inputs
    if not username or not message:
        return redirect(url_for('main_page', error='Username and message are required'))

    # Regular expression to validate username (example pattern)
    if not re.match(r'^[a-zA-Z0-9_]{3,20}$', username):
        return redirect(url_for('main_page', error='Invalid username'))

    # Insert the message into the database
    insert_user_message_in_db(username, message)

    # Redirect to the main page
    return redirect(url_for('main_page'))

@app.route('/')
def main_page():
    # Fetch and display messages securely
    with dbapi2.connect(current_app.config['dsn']) as connection:
        cursor = connection.cursor()
        # Use parameterized queries to prevent SQL injection
        statement = "SELECT username, message FROM messages ORDER BY id DESC"
        cursor.execute(statement)
        messages = cursor.fetchall()

    # Render the main page with messages
    return render_template('main.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
