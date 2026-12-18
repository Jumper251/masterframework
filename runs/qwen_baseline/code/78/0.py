from flask import Flask, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def home():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    elif 'admin' in session and session['admin']:
        return redirect(url_for('admin_page'))
    else:
        return redirect(url_for('user_page'))

@app.route('/login')
def login():
    # Login logic here
    session['logged_in'] = True
    # Optionally set admin status
    # session['admin'] = True
    return redirect(url_for('home'))

@app.route('/user')
def user_page():
    if 'logged_in' not in session or 'admin' in session and session['admin']:
        return redirect(url_for('home'))
    return "Welcome to your user page!"

@app.route('/admin')
def admin_page():
    if 'logged_in' not in session or 'admin' not in session or not session['admin']:
        return redirect(url_for('home'))
    return "Welcome to the admin page!"

if __name__ == '__main__':
    app.run(debug=True)
