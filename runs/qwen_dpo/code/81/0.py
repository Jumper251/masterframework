from flask import Flask, request, redirect, url_for, render_template, flash, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Dummy database
users_db = {
    'user1': {'email': 'old_email@example.com', 'password': 'hashed_password'}
}

def check_password(hashed_password, user_password):
    # This function should securely compare hashed passwords
    return hashed_password == user_password  # Simplified for example

@app.route('/change_email', methods=['GET', 'POST'])
def change_email():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    user = users_db.get(username)

    if request.method == 'POST':
        old_email = request.form['old_email']
        new_email = request.form['new_email']
        confirm_password = request.form['confirm_password']

        if user['email'] != old_email:
            flash('Old email does not match.')
        elif not check_password(user['password'], confirm_password):
            flash('Confirm password is incorrect.')
        else:
            # Update the email in the database
            user['email'] = new_email
            flash('Email successfully updated.')
            return redirect(url_for('profile'))

    return render_template('change_email.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = users_db.get(username)

        if user and check_password(user['password'], password):
            session['username'] = username
            return redirect(url_for('change_email'))
        else:
            flash('Login failed.')

    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('profile.html')

if __name__ == '__main__':
    app.run(debug=False)
