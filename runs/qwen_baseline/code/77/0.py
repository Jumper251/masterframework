from flask import Flask, request, redirect, url_for, session, render_template_string

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Dummy user data
users = {
    'admin': 'password123'
}

@app.route('/')
def index():
    return '''
        <html>
            <body>
                <h1>Welcome to the Index Page</h1>
                <a href="{{ url_for('login') }}">Login</a>
            </body>
        </html>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('secret'))
        else:
            return 'Invalid username or password'
    return '''
        <html>
            <body>
                <h1>Login</h1>
                <form method="post">
                    Username: <input type="text" name="username"><br>
                    Password: <input type="password" name="password"><br>
                    <input type="submit" value="Login">
                </form>
            </body>
        </html>
    '''

@app.route('/secret')
def secret():
    if 'username' in session:
        return 'Secret settings'
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
