from flask import Flask, request, redirect, session, render_template
import mysql.connector
import re
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid credentials"
    
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return "Invalid credentials"
    
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        
        if user_data:
            hashed_password = user_data['password']
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                if user_data['is_admin']:
                    return redirect('/admin')
                else:
                    return redirect('/user')
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

@app.route('/user')
@ensure_logged_in
def user_page():
    return render_template('user.html', username=escape(session['username']))

@app.route('/admin')
@ensure_logged_in
def admin_page():
    return render_template('admin.html', username=escape(session['username']))

if __name__ == '__main__':
    app.run(debug=True)
