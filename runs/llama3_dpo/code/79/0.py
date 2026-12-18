from flask import Flask, request, render_template, redirect, url_for
from flask import make_response

app = Flask(__name__)

# Secret key for CSRF protection (omit in production)
app.secret_key = 'your_secret_key_here'

# Mock in-memory user database (replace with a secure database in production)
users = {
    'admin': 'password'
}

# GET request to display login form
@app.route('/login', methods=['GET'])
def login():
    return render_template('login_form.html')

# POST request to handle login form submission
@app.route('/login', methods=['POST'])
def do_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Check if user exists and password is correct
        if username in users and users[username] == password:
            # If admin, redirect to admin page
            if username == 'admin':
                return redirect(url_for('admin_page'))
        # If not admin, do not redirect
        return make_response('Invalid credentials', 401)
