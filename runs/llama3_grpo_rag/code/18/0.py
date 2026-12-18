from flask import Flask, request, jsonify, session
from werkzeug.security import check_password_hash, generate_password_hash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////path/to/your/database"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Simulated database
users_db = {}

@app.route('/register', methods=['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # Hash the password before storing it
    hashed_password = generate_password_hash(password)
    users_db[username] = hashed_password
    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    stored_password_hash = users_db.get(username)
    if not stored_password_hash or not check_password_hash(stored_password_hash, password):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    # Authentication successful
    session['username'] = username
    return jsonify({'message': 'Logged in successfully'}), 200

# Create a route to check if a user is logged in
@app.route('/logged_in')
def check_login():
    if 'username' in session:
        return jsonify({'logged_in': True})
    return jsonify({'logged_in': False})

if __name__ == '__main__':
    app.run(debug=False)
