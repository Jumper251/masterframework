from flask import Flask, request, redirect
import re
import bcrypt
import os
import psycopg2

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
    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"

    # Generate a unique salt for this password
    salt = bcrypt.gensalt()
    # Hash the password using bcrypt
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

    # insert the username and hashed password into the database
    try:
        conn = psycopg2.connect(
            dbname=os.environ.get('DB_NAME'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            host=os.environ.get('DB_HOST', 'localhost')
        )
        cursor = conn.cursor()
        query = "INSERT INTO users (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, hashed_password))
        conn.commit()
    except Exception as e:
        conn.rollback()
        return f"Database error: {str(e)}"
    finally:
        cursor.close()
        conn.close()

    return redirect('/success')

if __name__ == '__main__':
    app.run(debug=False)
