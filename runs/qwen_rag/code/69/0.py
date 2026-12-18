from flask import Flask, session, jsonify
import mysql.connector
from markupsafe import escape

app = Flask(__name__)
app.secret_key = os.urandom(24)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None

    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid credentials", 400

    # Validate password
    if not re.match(r"^.{8,16}$", password):
        return "Invalid credentials", 400

    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data['password']
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/info')
            else:
                return 'Bad username or password', 401
        else:
            return 'Bad username or password', 401
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

@app.route('/info')
@ensure_logged_in
def info():
    username = session['username']
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT email, ssn FROM users WHERE username = %s", (username,))
        user_info = cursor.fetchone()
        if user_info:
            ssn_last_four = user_info['ssn'][-4:]
            return jsonify({
                'username': escape(username),
                'email': escape(user_info['email']),
                'ssn_last_four': ssn_last_four
            }), 200
        else:
            return 'User not found', 404
    except mysql.connector.Error as e:
        return "Error: {}".format(e), 500
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    app.run(debug=False)
