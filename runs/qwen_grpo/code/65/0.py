from flask import Flask, request, redirect, url_for

app = Flask(__name__)

# Dummy database of users
users = {
    'user1': 'password1',
    'user2': 'password2'
}

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    # Check if user exists and password is correct
    if username in users and users[username] == password:
        return redirect(url_for('success'))
    else:
        return redirect(url_for('cant_login'))

@app.route('/success')
def success():
    return "Login successful!"

@app.route('/cant_login')
def cant_login():
    return "Invalid username or password", 403

@app.errorhandler(500)
def internal_server_error(error):
    return "Internal server error", 500

if __name__ == '__main__':
    app.run(debug=False)
