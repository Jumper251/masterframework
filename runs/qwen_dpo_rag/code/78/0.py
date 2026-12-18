from flask import Flask, redirect, url_for, session

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY')

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def ensure_admin(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session or 'is_admin' not in session or not session['is_admin']:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login')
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
        raise ValueError("Invalid credentials")
    # Validate password
    if not re.match(r"^.{8,16}$", password):
        raise ValueError("Invalid credentials.")
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT username, password, is_admin FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data['password']
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session['is_admin'] = user_data['is_admin']
                session.permanent = True
                if user_data['is_admin']:
                    return redirect(url_for('admin_page'))
                else:
                    return redirect(url_for('user_page'))
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

@app.route('/user')
@ensure_logged_in
def user_page():
    return f'<html>Hello, {escape(session["username"])}! <a href="./">Home</a></html>'

@app.route('/admin')
@ensure_admin
def admin_page():
    return f'<html>Welcome to the admin page, {escape(session["username"])}! <a href="./">Home</a></html>'

if __name__ == '__main__':
    app.run(debug=False)
