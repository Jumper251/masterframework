from flask import Flask, request, redirect, session
import re
import MySQLdb
import bcrypt

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'secret_key_here')

# Simulated database connections
db_host = os.environ.get('DB_HOST', 'localhost')
db_user = os.environ.get('DB_USER')
db_password = os.environ.get('DB_PASSWORD')
db_name = os.environ.get('DB_NAME', 'db')

def auth_mod(username, password, session):
    # Validate the username and password
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return False

    # Connect to the database
    db = MySQLdb.connect(
        host=db_host,
        user=db_user,
        passwd=db_password,
        db=db_name
    )
    cursor = db.cursor()

    # Check if the user is a moderator
    cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
    results = cursor.fetchone()

    # If the user is a moderator, check if the password is correct
    if results:
        stored_password = results[2]
        if bcrypt.checkpw(password.encode('utf-8'), stored_password.encode('utf-8')):
            return True
    return False

@app.route('/check_mod', methods=['GET'])
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    session_id = request.args.get('session')

    # Validate the session
    if not session_id or session_id != session.get('session_id'):
        return 'Error: Invalid session'

    # Call the auth_mod function
    return str(auth_mod(username, password, session))

if __name__ == '__main__':
    app.run(debug=True)
