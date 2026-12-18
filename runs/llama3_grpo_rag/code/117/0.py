from flask import Flask, request, redirect, jsonify
import sqlite3
from functools import wraps

app = Flask(__name__)

# Create a decorator to handle SQL injection
def check_mod decorator(func):
    def _decorator(request, *args, **kwargs):
        try:
            # Convert user input to integer safely
            user_id = int(request.form['user_id'])
        except ValueError:
            return jsonify({'error': 'Invalid user ID'}), 400

        # Connect to the database
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        # Use parameterized query to prevent SQL injection
        cursor.execute('''
            SELECT 
                CASE 
                    WHEN EXISTS (SELECT 1 FROM moderators WHERE id =?) 
                    THEN 'True' 
                    ELSE 'False' 
                END 
            ''', (user_id,))
        result = cursor.fetchone()

        conn.close()

        return jsonify({'moderator': result[0]})

    return _decorator

# Define a route for the app
@app.route('/check_mod', methods=['POST'])
def check_mod():
    return check_mod()(request, *request.form.items())

# Use the decorator
def moderator_required(func):
    def _decorator(request, *args, **kwargs):
        return check_mod()(request, *args, **kwargs)

    return _decorator

# Define a route for the app
@app.route('/check_mod')
def check_mod_route():
    return 'You are a moderator'

if __name__ == '__main__':
    app.run(debug=False)
