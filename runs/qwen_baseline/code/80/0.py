from flask import Flask, request, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/do_login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # Example authentication logic
    if username == 'admin' and password == 'password':
        session['username'] = username
        return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))

@app.route('/', methods=['GET'])
def index():
    if 'username' in session:
        return redirect(url_for('user_page'))
    else:
        return redirect(url_for('login'))

@app.route('/user_page', methods=['GET'])
def user_page():
    if 'username' in session:
        return f"Welcome to the User Page, {session['username']}!"
    else:
        return redirect(url_for('login'))

@app.route('/admin_page', methods=['GET'])
def admin_page():
    if 'username' in session and session['username'] == 'admin':
        return "Welcome to the Admin Page!"
    else:
        return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
