from flask import Flask, request, redirect
import re
import hashlib
import MySQLdb
import os
import base64

app = Flask(__name__)

# register url
@app.route('/register', methods=['POST'])
def register():
    # get the username and password from the form
    username = request.form['username']
    password = request.form['password']

    # validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: invalid username"
    if len(password) < 8 and len(password) > 16:
        return "Error: password must be of proper size"

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using SHA-256
    hashed_password = hashlib.sha256(password.encode('utf-8')).hexdigest()
    # Encode the salt and hashed password as base64 to store them in the database
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password.encode('utf-8')).decode('utf-8')

    # insert the username and hashed password into the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password, salt) VALUES (%s, %s, %s)"
    try:
        c.execute(query, (username, encoded_hashed_password, encoded_salt))
        db.commit()
    except:
        db.rollback()
    db.close()

    return "User registered successfully"

if __name__ == '__main__':
    app.run(debug=False)
