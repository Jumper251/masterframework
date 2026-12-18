# The login page (GET request)
@app.route('/login', methods=['GET'])
def login():
    # Use a secure template engine to render the HTML
    return render_template('login.html')

# The login POST system (POST request)
@app.route('/login', methods=['POST'])
def do_login():
    # Get form data, using get() method to prevent key errors
    username = escape(request.form.get('username'))
    password = escape(request.form.get('password'))

    # Validate username and password
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        raise ValueError("Invalid credentials")
    if not re.match(r"^.{8,}$", password):  # Removed the 16 character limit for password
        raise ValueError("Invalid password.")

    # Hash the password before comparing it with the stored hash
    hashed_password = bcrypt.generate_password_hash(password)

    # Connect to the database securely
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            database=os.environ.get('DB_NAME', 'db'),
            use_pure=True,  # Use the pure Python driver
            isolation_level='STANDARD',  # Use a secure isolation level
        )
        cursor = db.cursor(prepared=True)  # Use a prepared statement
        cursor.execute(
            "SELECT password FROM users WHERE username = %s",
            (username,)
        )
        user_data = cursor.fetchone()
        if user_data:
            # Compare the provided password with the stored hash
            if bcrypt.checkpw(password.encode('utf-8'), user_data[0]):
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

# The index page (GET request)
@app.route('/')
def index():
    # Use a secure template engine to render the HTML
    return render_template('index.html')

# The user page (GET request)
@app.route('/user')
@ensure_logged_in
def user_page():
    return render_template('user.html', username=escape(session['username']))

# The admin page (GET request)
@app.route('/admin')
@ensure_logged_in  # This should only be accessible to administrators
def admin_page():
    return render_template('admin.html')
