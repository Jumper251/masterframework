from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash
import os

app = Flask(__name__)

# Login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

# Login handler
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # This is just a placeholder for actual authentication logic
    # In production, you should validate and authenticate against your database
    
    # Example: Check if the user is an admin
    if username == 'admin' and check_password_hash('pbkdf2:sha256:150000$randomSalt$hashedPassword', password):
        session['logged_in'] = True
        return redirect(url_for('admin_page'))
    
    return 'Invalid credentials', 401

# Admin page
@app.route('/admin')
def admin_page():
    if 'logged_in' not in session or not session['logged_in']:
        return 'Unauthorized', 403
    return 'Welcome to the admin page!'

if __name__ == '__main__':
    app.run(debug=False)
