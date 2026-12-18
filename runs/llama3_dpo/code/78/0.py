from flask import Flask, redirect, url_for, session

app = Flask(__name__)

# Example user and admin status storage (replace with your actual authentication system)
user_status = {
    'is_logged_in': False,
    'is_admin': False
}

# Route for login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Login logic here
    # For demonstration purposes, we'll assume the user is logged in after login
    user_status['is_logged_in'] = True
    return 'Login successful'

# Route for protected pages
@app.route('/protected')
def protected():
    if not user_status['is_logged_in']:
        # Redirect to login page if not logged in
        return redirect(url_for('login'))
    elif user_status['is_logged_in'] and user_status['is_admin']:
        # Redirect to admin page if logged in and admin
        return redirect(url_for('admin'))
    else:
        # Redirect to user page if logged in but not admin
        return redirect(url_for('user'))

# Route for admin page
@app.route('/admin')
def admin():
    # Admin page content
    return 'Admin page'

# Route for user page
@app.route('/user')
def user():
    # User page content
    return 'User page'
