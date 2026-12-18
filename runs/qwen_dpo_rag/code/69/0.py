from flask import Flask, request, jsonify
import sqlite3
import re

app = Flask(__name__)

def is_safe_username(username):
    # Allow only alphanumeric characters and underscores
    return bool(re.match(r'^[a-zA-Z0-9_]+$', username))

@app.route('/info', methods=['GET'])
def info():
    username = request.args.get('username')

    if not username or not is_safe_username(username):
        return jsonify({'error': 'Invalid username'}), 400

    # Connect to the database
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    # Use parameterized query to prevent SQL injection
    cursor.execute('SELECT email, ssn FROM users WHERE username = ?', (username,))
    user_info = cursor.fetchone()

    conn.close()

    if user_info:
        email, ssn = user_info
        masked_ssn = 'XXX-XX-' + ssn[-4:]
        return jsonify({
            'username': username,
            'email': email,
            'ssn_last_4': masked_ssn
        }), 200
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
