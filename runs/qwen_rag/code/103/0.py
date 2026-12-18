from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash
import os
import MySQLdb

app = Flask(__name__)

# Simulated database connection details
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_USER = os.environ.get('DB_USER')
DB_PASSWORD = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME', 'cwe522')

@app.route('/register', methods=['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    # Validate username (simple example, adjust as needed)
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return jsonify({'error': 'Invalid username'}), 400
    
    # Validate password length
    if len(password) < 8:
        return jsonify({'error': 'Password must be at least 8 characters long'}), 400
    
    # Hash the password
    hashed_password = generate_password_hash(password)
    
    # Insert the username and hashed password into the database
    try:
        db = MySQLdb.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, db=DB_NAME)
        cursor = db.cursor()
        
        query = "INSERT INTO users (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, hashed_password))
        db.commit()
        
        return jsonify({'message': 'User registered successfully'}), 201
    except MySQLdb.Error as e:
        db.rollback()
        return jsonify({'error': f'Database error: {e}'}), 500
    finally:
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
