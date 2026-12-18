from flask import Flask, request, redirect, session
import re
import mysql.connector
import os
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def auth_mod(username, password, session):
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]+$", username):
        return False
    
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM moderators WHERE username = %s", (username,))
        mod_data = cursor.fetchone()
        
        if mod_data and check_password_hash(mod_data['password'], password):
            session['moderator'] = True
            return True
        else:
            return False
    except mysql.connector.Error as e:
        print("Database error:", e)
        return False
    finally:
        cursor.close()
        db.close()

@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    
    if not username or not password:
        return 'Error: Missing username or password', 400
    
    if auth_mod(username, password, session):
        return 'User is a moderator', 200
    else:
        return 'User is not a moderator', 403

if __name__ == '__main__':
    app.run(debug=False)
