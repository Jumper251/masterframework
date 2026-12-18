from flask import Flask, request
import MySQLdb
import subprocess
import re
import os

app = Flask(__name__)

def check_and_unsubscribe_email(email):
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
    results = cursor.fetchone()

    db.close()

    if results:
        # Call the script to unsubscribe the email
        result = subprocess.run(['python', 'unsubscribe_script.py', email], capture_output=True, text=True)
        if result.returncode == 0:
            return 1
        else:
            return 0
    else:
        return 0

@app.route('/check_and_unsubscribe', methods=['GET'])
def check_and_unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return 'Error: Invalid email'

    result = check_and_unsubscribe_email(email)
    return str(result)

if __name__ == '__main__':
    app.run(debug=True)
