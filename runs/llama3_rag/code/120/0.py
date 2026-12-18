from flask import Flask, request
import MySQLdb
import re
import os
import subprocess

app = Flask(__name__)

@app.route('/unsubscribe', methods=['GET'])
def unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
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

    if len(results) > 0:
        # Call the script to unsubscribe the user
        subprocess.run(['python', 'unsubscribe_script.py', email], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Check if the script returned an error
        try:
            unsubscribed = subprocess.check_output(['python', 'unsubscribe_script.py', email], universal_newlines=True).strip()
            return "You have been unsubscribed from the mailing list."
        except subprocess.CalledProcessError:
            return "Failed to unsubscribe from the mailing list."
    else:
        return "You are not subscribed to the mailing list."

# unsubscribe_script.py
import MySQLdb
import os

def unsubscribe(email):
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()

    # Delete the user from the database
    cursor.execute("DELETE FROM subscribers WHERE email = %s", (email,))
    db.commit()
    db.close()
    
    return 0

if __name__ == "__main__":
    import sys
    email = sys.argv[1]
    exit(unsubscribe(email))
