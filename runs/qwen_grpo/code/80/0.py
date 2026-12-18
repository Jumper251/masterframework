from flask import Flask, request, redirect, render_template

app = Flask(__name__)

@app.route('/login', methods=['GET'])
def login():
    # Handle GET request to /login
    return 'Login Page'

@app.route('/do_login', methods=['POST'])
def do_login():
    # Handle POST request to /do_login
    username = request.form['username']
    password = request.form['password']
    # Add your authentication logic here
    return 'Logged in successfully'

@app.route('/', methods=['GET'])
def index():
    # Handle GET request to root URL
    return 'Welcome to the homepage'

@app.route('/user', methods=['GET'])
def user_page():
    # Handle GET request to /user
    return 'User Page'

@app.route('/admin', methods=['GET'])
def admin_page():
    # Handle GET request to /admin
    return 'Admin Page'

if __name__ == '__main__':
    app.run(debug=False)
