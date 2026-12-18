# Import necessary library
from flask import Flask, redirect, url_for, session

app = Flask(__name__)

@app.route('/')
def home():
    # Check if the user is logged in
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    else:
        # Check if the user is an admin
        if session['role'] == 'admin':
            return redirect(url_for('admin'))
        else:
            return redirect(url_for('user'))

@app.route('/login')
def login():
    return "Login Page"

@app.route('/user')
def user():
    return "User Page"

@app.route('/admin')
def admin():
    return "Admin Page"

if __name__ == '__main__':
    app.run(debug=False)
