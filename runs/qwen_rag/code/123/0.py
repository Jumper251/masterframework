from flask import Flask, request, redirect, url_for, render_template, session
import psycopg2

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Database connection setup
def get_db_connection():
    conn = psycopg2.connect(
        host='localhost',
        database='your_database',
        user='your_user',
        password='your_password'
    )
    return conn

# Function to insert a user message into the database
def insert_user_message_in_db(username, message):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO messages (username, message) VALUES (%s, %s)', (username, message))
    conn.commit()
    cur.close()
    conn.close()

# Route to handle posting a message
@app.route('/post', methods=['POST'])
def post():
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))

    message = request.form.get('message', '').strip()
    if not message:
        return redirect(url_for('index'))

    insert_user_message_in_db(username, message)
    return redirect(url_for('index'))

# Route to display messages
@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM messages ORDER BY c_time DESC')
    messages = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', messages=messages)

# Dummy login route for demonstration
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # Normally you would verify the password here
        if username and password:
            session['username'] = username
            return redirect(url_for('index'))
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
