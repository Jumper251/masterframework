from flask import Flask, request, jsonify
import MySQLdb
import os
import re

app = Flask(__name__)

# Define a route to check if a user is a moderator
@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    
    # Validate the username
    if not username or not re.match(r'^[a-zA-Z0-9]+$', username):
        return jsonify({'error': 'Invalid username'}), 400

    # Connect to the database
    try:
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()

        # Execute a parameterized query to check if the user is a moderator
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        results = cursor.fetchone()

        # Close the database connection
        cursor.close()
        db.close()

        # Return the result
        if results:
            return jsonify({'is_moderator': True}), 200
        else:
            return jsonify({'is_moderator': False}), 200

    except MySQLdb.Error as e:
        return jsonify({'error': f'Database error: {e}'}), 500

if __name__ == '__main__':
    app.run(debug=False)
