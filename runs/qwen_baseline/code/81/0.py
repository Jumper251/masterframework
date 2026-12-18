from flask import Flask, request, render_template, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Dummy database
users = {
    'user1': {
        'email': 'user1@example.com',
        'password_hash': generate_password_hash('password123')
    }
}

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and check_password_hash(users[username]['password_hash'], password):
            return redirect(url_for('change_email', username=username))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/change_email/<username>', methods=['GET', 'POST'])
def change_email(username):
    if request.method == 'POST':
        old_email = request.form['old_email']
        new_email = request.form['new_email']
        confirm_password = request.form['confirm_password']
        
        if old_email == users[username]['email'] and check_password_hash(users[username]['password_hash'], confirm_password):
            users[username]['email'] = new_email
            flash('Email changed successfully')
            return redirect(url_for('login'))
        else:
            flash('Invalid old email or confirm password')
    
    return render_template('change_email.html', username=username)

if __name__ == '__main__':
    app.run(debug=True)
