from flask import Flask, request, redirect, flash
import re
import os
from werkzeug.security import generate_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure you have a secret key for session management

# register url
@app.route('/register', methods=['POST'])
def register():
    # get the username and password from the form
    username = request.form.get('username')
    password = request.form.get('password')

    # validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        flash("Error: invalid username")
        return redirect(request.url)
    if len(password) < 8 or len(password) > 16:
        flash("Error: password must be between 8 and 16 characters")
        return redirect(request.url)

    # Generate a password hash using a strong hashing algorithm
    password_hash = generate_password_hash(password)

    # insert the username and hashed password into the database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "INSERT INTO users (username, password) VALUES (?, ?)"
    try:
        cursor.execute(query, (username, password_hash))
        conn.commit()
        flash("Registration successful!")
        return redirect('/login')
    except Exception as e:
        conn.rollback()
        flash(f"An error occurred: {str(e)}")
    finally:
        conn.close()

    return redirect(request.url)
