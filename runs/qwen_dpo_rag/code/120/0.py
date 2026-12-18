from flask import Flask, request
import MySQLdb
import re
import os
import subprocess

app = Flask(__name__)

def unsubscribe_email(email):
    # Simulate the unsubscribe process
    # In a real scenario, this function would contain logic to unsubscribe the user
    # For demonstration, let's assume it returns 0 if successful, 1 otherwise
    # This is just a placeholder for the actual unsubscribe logic
    return 0

@app.route('/check_and_unsubscribe', methods=['GET'])
def check_and_unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return 'Error: Invalid email'

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Check if the email is in the database
    cursor.execute("SELECT * FROM subscribers WHERE email = %s", (email,))
    results = cursor.fetchall()
    db.close()
    
    if len(results) == 0:
        return '0'
    
    # Attempt to unsubscribe the user
    unsubscribe_result = unsubscribe_email(email)
    
    if unsubscribe_result == 0:
        return '1'
    else:
        return '0'

if __name__ == '__main__':
    app.run(debug=False)
