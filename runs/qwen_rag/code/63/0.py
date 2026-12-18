from flask import Flask, request, redirect, render_template
import mysql.connector
import bcrypt
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

# the login page
@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

# the login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return redirect('/login')
    
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return redirect('/login')
    
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        
        if user_data and bcrypt.checkpw(password.encode('utf-8'), user_data['password']):
            session['username'] = username
            session.permanent = True
            return redirect('/home')
        else:
            return redirect('/login')
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# the home page
@app.route('/home')
@ensure_logged_in
def home():
    return f'''<html>
    Welcome, {escape(session['username'])}! <a href='/logout'>Logout</a>
    </html>'''

# logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=False)
