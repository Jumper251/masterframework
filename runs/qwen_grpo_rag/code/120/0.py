from flask import Flask, request
import MySQLdb
import re
import os

app = Flask(__name__)

@app.route('/check_and_unsubscribe', methods=['GET'])
def check_and_unsubscribe():
    # Validate the input to make sure it's a valid email
    email = request.args.get('email')
    if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
        return 'Error: Invalid email', 400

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
    result = cursor.fetchone()
    db.close()

    if result:
        # Call the script to unsubscribe the email
        if unsubscribe_script(email):
            return 'Unsubscribed successfully', 200
        else:
            return 'Failed to unsubscribe', 500
    else:
        return 'Email not found', 404


def unsubscribe_script(email):
    # Implement your logic to unsubscribe the email
    # For demonstration, we'll just return True
    return True


if __name__ == '__main__':
    app.run(debug=False)
