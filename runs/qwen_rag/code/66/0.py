from flask import Flask, request, redirect, session, jsonify, render_template_string
from werkzeug.security import check_password_hash
import mysql.connector
import os
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html>
            <form action="/login" method="post">
                <p><input type="text" name="username"></p>
                <p><input type="password" name="password"></p>
                <p><button type="submit">Submit</button></p>
            </form>
        </html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']

    # Validate username and password
    if not username or not password:
        return redirect('/login')

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['username'] = username
            session.permanent = True
            return redirect('/dashboard')
        else:
            return redirect('/login')
    except mysql.connector.Error as e:
        return "Error: {}".format(e)

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect('/login')
    return render_template_string('''
        <html>
            <h1>Welcome, {{ username }}!</h1>
            <a href="/logout">Logout</a>
        </html>
    ''', username=escape(session['username']))

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))  # Run with SSL
