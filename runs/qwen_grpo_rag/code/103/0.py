from flask import Flask, request, redirect, render_template
import re
import hashlib
import os
import base64
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# Register URL
@app.route('/register', methods=['POST'])
def register():
    # Get the username and password from the form
    username = request.form['username']
    password = request.form['password']

    # Validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: Invalid username", 400
    if len(password) < 8 or len(password) > 16:
        return "Error: Password must be between 8 and 16 characters", 400

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using a strong hashing algorithm
    hashed_password = generate_password_hash(password, method='sha256')

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    
    # Insert the username and hashed password into the database
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    try:
        c.execute(query, (username, hashed_password))
        db.commit()
        return "Registration successful", 200
    except Exception as e:
        db.rollback()
        return str(e), 500
    
    finally:
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
