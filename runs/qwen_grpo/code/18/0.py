from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb

app = Flask(__name__)

# Function to connect to the MySQL database
def get_db_connection():
    conn = MySQLdb.connect(host='localhost', user='username', passwd='password', db='database_name')
    return conn

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data['username']
    password = data['password']

    # Connect to the database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Query to check if the user exists
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    result = cursor.fetchone()

    if result:
        stored_password_hash = result[2]  # Assuming the hashed password is stored in column index 2
        if hashlib.sha256(password.encode()).hexdigest() == stored_password_hash:
            session['logged_in'] = True
            session['username'] = username
            return jsonify({'message': 'Login successful'}), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
    else:
        return jsonify({'error': 'User does not exist'}), 404

if __name__ == "__main__":
    app.run(debug=False)
