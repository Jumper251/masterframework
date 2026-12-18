from flask import Flask, request, redirect, url_for, escape
import sqlite3  # Use a safe database library
from sqlite3 import Error

app = Flask(__name__)
# Use a secure secret key
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or os.urandom(24)

# Use a secure method to store and retrieve the session
app.config['SESSION_TYPE'] = 'filesystem'
Session = Session()

# Ensure the session is secure
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Use a safe way to connect to the database
def create_connection(db_file):
    """ create a database connection to the SQLite database
        specified by the db_file
    :param db_file: database file
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except Error as e:
        print(e)

# Use parameterized queries to prevent SQL injection
def insert_user_message_in_db(username, message):
    """Insert a message into the database
    :param conn: the Connection object
    :param username: the username of the user
    :param message: the message to be inserted
    :return:
    """
    sql = """INSERT INTO messages (username, message)
             VALUES (?,?)"""
    try:
        with create_connection('database.db') as conn:
            cur = conn.cursor()
            cur.execute(sql, (escape(username), escape(message)))
            conn.commit()
    except Error as e:
        print(e)

@app.route('/post', methods=['POST'])
def post():
    # Get the username and message from the request, using secure methods
    username = escape(request.form.get('username'))
    message = escape(request.form.get('message'))

    # Validate the input
    if not (isinstance(username, str) and username.isalnum()):
        return jsonify({'error': 'Invalid username'}), 400

    # Process the sanitized input safely
    insert_user_message_in_db(username, message)

    # Redirect the user to the main page
    return redirect(url_for('main'))

# Display the messages
@app.route('/messages', methods=['GET'])
def get_messages():
    try:
        # Use parameterized queries to prevent SQL injection
        cursor = create_connection('database.db').cursor()
        cursor.execute('SELECT * FROM messages ORDER BY c_time DESC')
        messages = cursor.fetchall()
        # Use safe HTML escaping for the messages
        safe_messages = [escape(message[1]) for message in messages]
        return render_template('messages.html', messages=safe_messages)
    except Error as e:
        print(e)
        return jsonify({'error': 'Failed to retrieve messages'}), 500
