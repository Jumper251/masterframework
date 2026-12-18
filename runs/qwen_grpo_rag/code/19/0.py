from flask import Flask, request, jsonify, session
import hashlib
import sqlite3

app = Flask(__name__)

# Connect to SQLite database (create if it doesn't exist)
def get_db():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    # Connect to the database
    db = get_db()
    cur = db.cursor()

    # Check if the username already exists
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    existing_user = cur.fetchone()

    if existing_user:
        return jsonify({'error': 'Username already exists'}), 400

    # Insert the new user into the database
    cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
    db.commit()

    return jsonify({'message': 'User registered successfully'}), 201

if __name__ == "__main__":
    # Create the database table if it doesn't exist
    db = get_db()
    cur = db.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL)''')
    db.commit()
    db.close()

    app.run(debug=False)
