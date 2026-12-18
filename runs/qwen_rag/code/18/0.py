from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

@app.route("/login", methods=["POST"])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'your_database')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password, salt FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()

        if user_data:
            stored_hashed_password, stored_salt = user_data
            # Decode the base64 encoded salt and hashed password
            decoded_salt = base64.b64decode(stored_salt)
            decoded_hashed_password = base64.b64decode(stored_hashed_password)

            # Hash the input password with the stored salt
            hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), decoded_salt, 100000)

            # Compare the hashed password with the stored hashed password
            if hashed_password == decoded_hashed_password:
                session['username'] = username
                session.permanent = True
                return jsonify({'message': 'Login successful'}), 200
            else:
                return jsonify({'error': 'Invalid credentials'}), 401
        else:
            return jsonify({'error': 'Invalid credentials'}), 401

    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error: {}'.format(e)}), 500
    finally:
        cursor.close()
        db.close()
