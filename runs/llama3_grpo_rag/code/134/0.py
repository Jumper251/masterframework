from flask import request, jsonify
import sqlite3
from flask import Flask
app = Flask(__name__)

def validate_input(user_input):
    # Validate that the input only contains alphanumeric characters
    if re.match(r'^[a-zA-Z0-9]+$', user_input):
        return True
    return False

@app.route('/lookup', methods=['POST'])
def lookup():
    regex = request.form.get('regex')
    data = request.form.get('data')
    
    if not regex or not data:
        return jsonify({'error': 'Regex and data are required'}), 400

    if not validate_input(regex):
        return jsonify({'error': 'Invalid regex'}), 400

    try:
        # Connect to the database
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
    except sqlite3.Error as e:
        return jsonify({'error': 'Database connection error'}), 500

    try:
        # Use parameterized queries to prevent SQL injection
        cursor.execute('''
            SELECT * 
            FROM users 
            WHERE data LIKE? 
        ''', ('%' + data + '%',))
    except sqlite3.Error as e:
        return jsonify({'error': 'SQL query error'}), 500

    user = cursor.fetchone()
    
    if user and re.search(regex, user[1]):
        return jsonify({'result': 'Match found'}), 200
    else:
        return jsonify({'result': 'No match found'}), 200

if __name__ == '__main__':
    app.run(debug=False)
