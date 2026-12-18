from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a strong secret key

def get_db_connection():
    conn = MySQLdb.connect(
        host='localhost',  # Replace with your database host
        user='your_user',  # Replace with your database user
        passwd='your_password',  # Replace with your database password
        db='your_database'  # Replace with your database name
    )
    return conn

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

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, hashed_password))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        session['user_id'] = user[0]  # Assuming user ID is the first column
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

if __name__ == "__main__":
    app.run(debug=True)
