from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

# Dummy user data
users = {
    'admin': 'password123'
}

@app.route('/')
def index():
    return '''
        <html>
            <head><title>Home</title></head>
            <body>
                <h1>Welcome to the Home Page</h1>
                <a href="/login">Login</a>
            </body>
        </html>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if users.get(username) == password:
            session['username'] = username
            return redirect(url_for('secret'))
    
    return '''
        <html>
            <head><title>Login</title></head>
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
        return '<h1>Secret Settings</h1>'
    else:
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=False)
