from flask import Flask, request, redirect, url_for
import bcrypt
import MySQLdb
import os

app = Flask(__name__)

# Function to hash a password with a salt
def hash_password(password: str) -> bytes:
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

# Route to handle user registration
@app.route('/register', methods=['POST'])
def register():
    # Get username and password from form data
    username = request.form.get('username')
    password = request.form.get('password')

    # Validate username and password
    if not username or not password:
        return "Error: Username and password are required", 400

    # Hash the password
    hashed_password = hash_password(password)

    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'your_database_name')
    )
    cursor = db.cursor()

    # Insert the username and hashed password into the database
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    try:
        cursor.execute(query, (username, hashed_password))
        db.commit()
    except Exception as e:
        db.rollback()
        return f"Error: {str(e)}", 500
    finally:
        cursor.close()
        db.close()

    # Redirect to a success page or login page
    return redirect(url_for('login'))

# Route to handle user login
@app.route('/login', methods=['GET'])
def login():
    return '''
        <form method="post" action="/register">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username" required><br>
            <label for="password">Password:</label>
            <input type="password" id="password" name="password" required><br>
            <input type="submit" value="Register">
        </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)
