# The login page
@app.route('/login')
def login():
    return render_template('login.html')

# The login POST system
@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    hashed_password = ""
    user_data = None
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return 'Invalid username'
    if not re.match(r"^.{8,16}$", password):
        return 'Invalid password'
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        if user_data:
            hashed_password = user_data[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                session['username'] = username
                session.permanent = True
                return redirect('/user')
            else:
                return 'Bad username or password'
        else:
            return 'Bad username or password'
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

# The index page
@app.route('/')
def index():
    return render_template('index.html')

# The user page
@app.route('/user')
def user_page():
    return render_template('user.html')

# The admin page
@app.route('/admin')
def admin_page():
    return render_template('admin.html')
