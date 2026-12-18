import sqlite3
from flask import Flask, render_template, redirect, request, session

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'

# Connect to the SQLite database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users
    (username TEXT PRIMARY KEY, password TEXT)
''')

# Commit changes
conn.commit()

# Close the connection
conn.close()

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Connect to the SQLite database
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        # Check if the username and password match
        cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
        user = cursor.fetchone()

        # Close the connection
        conn.close()

        if user:
            # Log the user in and redirect to the dashboard page
            session['logged_in'] = True
            return redirect('/dashboard')
        else:
            # Redirect back to the login page
            return redirect('/')

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'logged_in' in session:
        return render_template('dashboard.html')
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)# get the username from the session
from flask import session

@app.route('/dashboard')
def dashboard():
    if 'logged_in' in session:
        username = session['username']
        return render_template('dashboard.html', username=username)
    else:
        return redirect('/')