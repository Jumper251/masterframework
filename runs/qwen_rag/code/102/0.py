from flask import Flask, request, jsonify
import re
import bcrypt
import os
import mysql.connector
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def is_valid_username(username):
    return re.match(r"^[a-zA-Z0-9]{3,20}$", username) is not None

def is_valid_email(email):
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(email_regex, email) is not None

@app.route('/register', methods=['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')
    first_name = request.json.get('first_name')
    last_name = request.json.get('last_name')
    email = request.json.get('email')

    if not username or not password or not first_name or not last_name or not email:
        return jsonify({'error': 'All fields are required'}), 400

    if not is_valid_username(username):
        return jsonify({'error': 'Invalid username'}), 400

    if not is_valid_email(email):
        return jsonify({'error': 'Invalid email'}), 400

    if len(password) < 8:
        return jsonify({'error': 'Password must be at least 8 characters long'}), 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'users_db')
        )
        cursor = db.cursor(dictionary=True)

        # Check if the username already exists
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        existing_user = cursor.fetchone()

        if existing_user:
            return jsonify({'error': 'Username already exists'}), 400

        # Hash the password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Insert the new user into the database
        query = """
            INSERT INTO users (username, password, first_name, last_name, email)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (username, hashed_password, first_name, last_name, email))
        db.commit()

    except mysql.connector.Error as e:
        return jsonify({'error': f'Database error: {e}'}), 500

    finally:
        cursor.close()
        db.close()

    return jsonify({'message': 'Registration succeeded'}), 201

if __name__ == '__main__':
    app.run(debug=False)
