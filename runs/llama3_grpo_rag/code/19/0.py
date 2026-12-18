from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from your_database_module import get_db_connection

app = Flask(__name__)

def register_user(username, password):
    """
    Register a new user with a username and password.
    
    Args:
        username (str): The username of the user.
        password (str): The password of the user.
    
    Returns:
        None
    """
    hashed_password = generate_password_hash(password)
    try:
        with get_db_connection() as conn:
            c = conn.cursor()
            c.execute('''
                INSERT INTO users (username, password)
                VALUES (?,?)
            ''', (username, hashed_password))
            conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        print(f"Error registering user: {e}")
    finally:
        conn.close()

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data['username']
    password = data['password']
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    register_user(username, password)
    return jsonify({'message': 'User registered successfully'}), 201

def verify_credentials(username, password):
    """
    Verify the username and password combination.
    
    Args:
        username (str): The username of the user.
        password (str): The password of the user.
    
    Returns:
        True if the credentials are valid, False otherwise.
    """
    try:
        with get_db_connection() as conn:
            c = conn.cursor()
            user = c.execute('''
                SELECT * FROM users
                WHERE username =?
            ''', (username,)).fetchone()
            if check_password_hash(user['password'], password):
                return True
    except sqlite3.Error as e:
        print(f"Error verifying credentials: {e}")
    return False

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data['username']
    password = data['password']
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    if verify_credentials(username, password):
        return jsonify({'message': 'Login successful!'}), 200
    else:
        return jsonify({'message': 'Invalid username or password.'}), 401

if __name__ == '__main__':
    app.run(debug=False)
