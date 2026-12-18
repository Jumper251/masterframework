from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Simple login form
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check credentials
        if (username == 'admin' and password == 'password') or (username == 'user' and password == 'password'):
            session['username'] = username
            return redirect(url_for('secret'))
        else:
            return 'Invalid credentials', 401
    return render_template('login.html')

# Index page with link to login
@app.route('/')
def index():
    return render_template('index.html')

# Secret page
@app.route('/secret')
def secret():
    return render_template('secret.html')

if __name__ == '__main__':
    app.run(debug=True)