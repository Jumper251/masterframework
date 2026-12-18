from flask import Flask, request, redirect, url_for, render_template
from werkzeug.security import check_password_hash
import mysql.connector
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
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return redirect(url_for('login'))

    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT username, password_hash FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data and check_password_hash(user_data['password_hash'], password):
            session['username'] = escape(user_data['username'])
            return redirect(url_for('home'))
        else:
            return redirect(url_for('login'))
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

@app.route('/home')
def home():
    if 'username' in session:
        return f"Welcome, {escape(session['username'])}!"
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))
