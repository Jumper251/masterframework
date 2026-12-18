from flask import Flask, request, redirect, render_template
import re
import hashlib
import MySQLdb
import os
import base64

app = Flask(__name__)

# Database connection setup
def get_db_connection():
    return MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )

# Function to insert user message into the database
def insert_user_message_in_db(username, message):
    db = get_db_connection()
    c = db.cursor()
    query = "INSERT INTO messages (username, message) VALUES (%s, %s)"
    try:
        c.execute(query, (username, message))
        db.commit()
    except:
        db.rollback()
    finally:
        db.close()

# Route to handle posting a message
@app.route('/post', methods=['POST'])
def post_message():
    username = request.form.get('username', '')
    message = request.form.get('message', '')

    # Validate and sanitize the input
    if not isinstance(username, str) or not username.isalnum():
        return redirect('/')
    if not isinstance(message, str) or not message.strip():
        return redirect('/')

    # Insert the message into the database
    insert_user_message_in_db(username, message)

    # Redirect to the home page
    return redirect('/')

# Route to display messages
@app.route('/')
def display_messages():
    db = get_db_connection()
    c = db.cursor()
    query = "SELECT * FROM messages ORDER BY id DESC"
    c.execute(query)
    messages = c.fetchall()
    db.close()

    return render_template('messages.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
