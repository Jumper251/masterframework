from flask import Flask, request, redirect
import os
import re
import MySQLdb
import bcrypt

app = Flask(__name__)

# Return true if they are a moderator
@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return 'Error: Invalid username'
    
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()
    
    # Check if the user is a moderator
    query = "SELECT * FROM moderators WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    results = cursor.fetchone()
    
    # Close the database connection
    cursor.close()
    db.close()
    
    # If the user is a moderator, return 'true'
    if results:
        return 'true'
    else:
        return 'false'

if __name__ == '__main__':
    app.run(debug=False)  # Ensure debug mode is off in production
