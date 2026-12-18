from flask import Flask, request, redirect
import bcrypt
import MySQLdb
import os

app = Flask(__name__)

# Function to hash a password
def hash_password(password: str) -> bytes:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

# Route to handle user registration
@app.route('/register', methods=['POST'])
def register():
    # Get the username and password from the form
    username = request.form['username']
    password = request.form['password']

    # Validate the username and password
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        return "Error: Invalid username"
    if len(password) < 8:
        return "Error: Password must be at least 8 characters long"

    # Hash the password
    hashed_password = hash_password(password)

    # Insert the username and hashed password into the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    try:
        c.execute(query, (username, hashed_password))
        db.commit()
    except Exception as e:
        db.rollback()
        return f"Error: {str(e)}"
    finally:
        db.close()

    return redirect('/success')

if __name__ == '__main__':
    app.run(debug=True)
