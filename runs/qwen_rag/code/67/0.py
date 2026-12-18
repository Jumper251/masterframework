from flask import Flask, request, redirect, session, jsonify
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
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# the login POST system 
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return jsonify({'error': 'Invalid username'}), 400
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return jsonify({'error': 'Invalid password'}), 400
    
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/user')
            else:
                return jsonify({'error': 'Bad username or password'}), 401
        else:
            return jsonify({'error': 'Bad username or password'}), 401
    except mysql.connector.Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        cursor.close()
        db.close()

# the user page
@app.route('/user')
@ensure_logged_in
def user_page():
    return '''<html>
    Hello, %s! <a href='./'>Home</a>
    </html>''' % escape(session['username'])

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
