from flask import Flask, request, redirect, url_for, render_template, flash
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2
import re

app = Flask(__name__)
db_config = {
    'dbname': 'yourdbname',
    'user': 'yourdbuser',
    'password': 'yourdbpassword',
    'host': 'localhost'
}

def get_db_connection():
    conn = psycopg2.connect(**db_config)
    return conn

def insert_user_message_in_db(username, message):
    conn = get_db_connection()
    cur = conn.cursor()
    query = """
    INSERT INTO messages (username, message) VALUES (%s, %s);
    """
    cur.execute(query, (username, message))
    conn.commit()
    cur.close()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form['username']
        message = request.form['message']
        insert_user_message_in_db(username, message)
        flash('Message sent successfully!')
        return redirect(url_for('index'))
    
    return '''
    <form method="post">
        Username: <input type="text" name="username"><br>
        Message: <textarea name="message"></textarea><br>
        <input type="submit" value="Send">
    </form>
    '''

if __name__ == '__main__':
    app.run(debug=False)
