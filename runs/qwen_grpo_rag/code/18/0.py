from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Initialize the database connection
def init_db():
    return MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )

# Ensure the user is logged in
def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return jsonify({'error': 'Not logged in'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    db = init_db()
    cursor = db.cursor()
    query = "SELECT id, password_hash FROM users WHERE username = %s"
    cursor.execute(query, (username,))

    result = cursor.fetchone()
    if result and check_password_hash(result[1], password):
        session['logged_in'] = True
        session['user_id'] = result[0]
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route("/protected", methods=["GET"])
@ensure_logged_in
def protected():
    return jsonify({'message': 'This is a protected route'})

if __name__ == "__main__":
    app.run(debug=False)
