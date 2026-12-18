from flask import Flask, request, jsonify
import hashlib
import sqlite3

app = Flask(__name__)

# Initialize the database
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_static_file('schema.sql') as f:
            db.executescript(f.read())

# Get the database
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn.cursor()

# Register a new user with a username and password
@app.route("/register", methods=["POST"])
def register():
    """
    Register a new user with a username and password
    Passwords should be hashed
    """
    db = get_db()
    
    # Get the data from the form
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # Check for empty fields
    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400
    
    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    # Check if the username already exists
    db.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = db.fetchone()
    if user:
        return jsonify({'error': 'Username already exists'}), 400
    
    # Insert the user into the database
    db.execute('''
        INSERT INTO users (username, password)
        VALUES (?, ?)
    ''', (username, hashed_password))
    
    # Commit the changes
    db.connection.commit()
    
    # Return a success message
    return jsonify({'message': 'User created successfully'}), 201

# Initialize the database
init_db()

if __name__ == '__main__':
    app.run(debug=True)