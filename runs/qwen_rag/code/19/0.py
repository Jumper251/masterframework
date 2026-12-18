from flask import Flask, request, jsonify, session
import hashlib
import sqlite3

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure a secret key is set for session management

# Connect to the SQLite database (ensure this file is secure and not publicly accessible)
DATABASE = 'users.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db_connection()
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Check if the username already exists
    existing_user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    if existing_user:
        return jsonify({'error': 'Username already exists'}), 400

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using PBKDF2 with 100,000 iterations
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # Encode the salt and hashed password as base64 to store them in the database
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

    # Insert the username and hashed password into the database
    try:
        db.execute("INSERT INTO users (username, password, salt) VALUES (?, ?, ?)", 
                   (username, encoded_hashed_password, encoded_salt))
        db.commit()
    except sqlite3.IntegrityError:
        db.rollback()
        return jsonify({'error': 'Database error'}), 500
    finally:
        db.close()

    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    db = get_db_connection()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    db.close()

    if user:
        salt = base64.b64decode(user['salt'])
        stored_hashed_password = base64.b64decode(user['password'])

        # Hash the provided password with the same salt
        hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)

        if hashed_password == stored_hashed_password:
            session['username'] = username
            return jsonify({'message': 'Login successful!'}), 200

    return jsonify({'message': 'Invalid username or password.'}), 401

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
