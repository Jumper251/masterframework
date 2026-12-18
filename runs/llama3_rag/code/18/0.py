from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import os
import re

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

# register url
@app.route('/login', methods=['POST'])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    # get the username and password from the form
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Validate username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return jsonify({'error': 'Invalid username'}), 401
    if not re.match(r"^.{8,16}$", password):
        return jsonify({'error': 'Invalid password'}), 401

    try:
        # Connect to the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password, salt FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            stored_password = user_data[0]
            salt = user_data[1]
            # Hash the password using PBKDF2 with 100,000 iterations
            hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
            # Check if the stored password matches the hashed password
            if hashed_password == stored_password:
                # Generate a unique session key
                session['session_key'] = os.urandom(16)
                return jsonify({'message': 'Login successful'}), 200
            else:
                return jsonify({'error': 'Invalid credentials'}), 401
        else:
            return jsonify({'error': 'User not found'}), 401
    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error'}), 500
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
