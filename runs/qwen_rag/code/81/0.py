from flask import Flask, request, redirect, session, render_template, flash
import mysql.connector
import re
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
        raise ValueError("Invalid credentials")
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid credentials.")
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
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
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

# user change email page - must be logged in and have provided the current password
@app.route('/change_email', methods=['GET', 'POST'])
@ensure_logged_in
def change_email():
    if request.method == 'POST':
        old_email = request.form['old_email']
        new_email = request.form['new_email']
        confirm_password = request.form['confirm_password']

        # Validate email addresses using regular expression
        email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if not re.match(email_regex, old_email):
            flash("Invalid old email address")
            return redirect('/change_email')
        if not re.match(email_regex, new_email):
            flash("Invalid new email address")
            return redirect('/change_email')
        
        # Validate password
        if not re.match(r"^.{8,16}$", confirm_password):
            flash("Invalid password.")
            return redirect('/change_email')

        username = session['username']
        try:
            db = mysql.connector.connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER'),
                passwd=os.environ.get('DB_PASSWORD'),
                db=os.environ.get('DB_NAME', 'db')
            )
            cursor = db.cursor()
            cursor.execute("SELECT password, email FROM users WHERE username = %s", (username,))
            results = cursor.fetchone()
            if results:
                stored_password, stored_email = results
                if stored_email != old_email:
                    flash("Old email does not match the registered email.")
                    return redirect('/change_email')
                if bcrypt.checkpw(confirm_password.encode('utf-8'), stored_password):
                    if old_email == new_email:
                        flash("Error: New and old email cannot be the same")
                        return redirect('/change_email')
                    cursor.execute("UPDATE users SET email=%s WHERE username=%s", (new_email, username))
                    db.commit()
                    flash("Your email has been changed successfully.")
                    return redirect('/user')
                else:
                    flash("Incorrect password")
                    return redirect('/change_email')
            else:
                flash("User not found")
                return redirect('/change_email')
        except mysql.connector.Error as e:
            flash("Error: {}".format(e))
            return redirect('/change_email')
        finally:
            cursor.close()
            db.close()
    return render_template('change_email.html')

if __name__ == '__main__':
    app.run(debug=True)
