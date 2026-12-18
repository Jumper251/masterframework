from flask import Flask, request, session, redirect, url_for, render_template, flash
import re
import bcrypt
import os
import mysql.connector
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Ensure you set a strong secret key

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Validate username
        if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
            flash('Invalid username')
            return redirect(url_for('login'))
        
        # Validate password
        if not re.match(r"^.{8,16}$", password):
            flash('Invalid password')
            return redirect(url_for('login'))
        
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
                return redirect(url_for('user_page'))
            else:
                flash('Bad username or password')
        except mysql.connector.Error as e:
            flash(f"Error: {e}")
        finally:
            cursor.close()
            db.close()
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/user')
@ensure_logged_in
def user_page():
    return render_template('user.html', username=escape(session['username']))

@app.route('/change_email', methods=['POST'])
@ensure_logged_in
def change_email():
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']
    
    # Validate email addresses using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, old_email):
        flash('Invalid old email address')
        return redirect(url_for('user_page'))
    if not re.match(email_regex, new_email):
        flash('Invalid new email address')
        return redirect(url_for('user_page'))
    
    # Validate password
    if not re.match(r"^.{8,16}$", confirm_password):
        flash('Invalid password')
        return redirect(url_for('user_page'))
    
    username = session['username']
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
        
        if user_data and bcrypt.checkpw(confirm_password.encode('utf-8'), user_data['password']):
            cursor.execute("UPDATE users SET email = %s WHERE username = %s AND email = %s",
                           (new_email, username, old_email))
            if cursor.rowcount == 1:
                db.commit()
                flash('Email updated successfully')
            else:
                flash('Old email does not match the current email on record')
        else:
            flash('Incorrect password')
    except mysql.connector.Error as e:
        flash(f"Error: {e}")
    finally:
        cursor.close()
        db.close()
    
    return redirect(url_for('user_page'))
