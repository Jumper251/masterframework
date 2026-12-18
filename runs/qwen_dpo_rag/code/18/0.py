from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import os
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

@app.route("/login", methods=["POST"])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return jsonify({'error': 'Invalid username'}), 400

    # Validate password length
    if not (8 <= len(password) <= 16):
        return jsonify({'error': 'Password must be between 8 and 16 characters'}), 400

    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'cwe522')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password_hash, salt FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()

        if user_data:
            stored_password_hash, stored_salt = user_data
            # Decode the base64 encoded salt
            decoded_salt = base64.b64decode(stored_salt)
            # Hash the provided password with the same salt
            hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), decoded_salt, 100000)
            # Encode the hashed password to compare with the stored hash
            encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

            if check_password_hash(stored_password_hash, encoded_hashed_password):
                session['username'] = username
                session.permanent = True
                return jsonify({'message': 'Login successful'})
            else:
                return jsonify({'error': 'Invalid credentials'}), 401
        else:
            return jsonify({'error': 'Invalid credentials'}), 401

    except MySQLdb.Error as e:
        return jsonify({'error': 'Database error'}), 500
    finally:
        cursor.close()
        db.close()
