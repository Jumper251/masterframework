from flask import Flask, request, jsonify
import os
import re
import MySQLdb
import bcrypt
from flask_talisman import Talisman

app = Flask(__name__)
# Enable Content Security Policy and other security headers
talisman = Talisman(app)

# Define allowed usernames
ALLOWED_USERNAMES = {'moderator1', 'moderator2', 'moderator3'}

# Function to log database queries (for demonstration purposes)
def log_query(query, params):
    print(f"Executing query: {query} with params: {params}")

@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    
    # Restrict user input to predefined values
    if username not in ALLOWED_USERNAMES:
        return jsonify({'error': 'Invalid username'}), 400

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Log the query
    log_query("SELECT * FROM moderators WHERE username = %s", (username,))

    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = cursor.fetchone()

    db.close()

    # Return the result of the query
    return jsonify({'is_moderator': bool(results)}), 200

if __name__ == '__main__':
    app.run(debug=False)
