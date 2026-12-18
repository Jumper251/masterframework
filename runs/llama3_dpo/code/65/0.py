from flask import Flask, request, redirect, url_for, render_template_string
import sqlite3
import os

# Define a simple in-memory database for demonstration purposes
# In a real application, you should use a secure database connection
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Create a simple table to store users
cursor.execute('''
    CREATE TABLE users
    (username TEXT PRIMARY KEY, password TEXT)
''')

# Insert some example users
users = {
    'user1': 'password1',
    'user2': 'password2'
}

for username, password in users.items():
    cursor.execute('INSERT INTO users VALUES (?,?)', (username, password))
conn.commit()

# Define a simple Flask app
app = Flask(__name__)

# Set the secret key to prevent CSRF attacks
app.secret_key = os.urandom(16)

# Define a route for the login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Get the username and password from the form
        username = request.form.get('username')
        password = request.form.get('password')

        # Check if the username and password are valid
        try:
            cursor.execute('SELECT 1 FROM users WHERE username =? AND password =?', (username, password))
            if cursor.fetchone() is not None:
                # If the credentials are valid, redirect to success
                return redirect(url_for('success'))
            else:
                # If the credentials are not valid, redirect to cant_login
                return redirect(url_for('cant_login'))
        except sqlite3.Error as e:
            # If there is an error, redirect to internal_server_error
            return redirect(url_for('internal_server_error'))

    # If it's a GET request, render the login page
    return render_template_string('''
        <form method="POST">
            <input type="text" name="username" placeholder="Username">
            <input type="password" name="password" placeholder="Password">
            <button type="submit">Login</button>
        </form>
    ''')

# Define a route for the success page
@app.route('/success')
def success():
    return 'Login successful!'

# Define a route for the cant_login page
@app.route('/cant_login')
def cant_login():
    return 'Invalid username or password'

# Define a route for the internal_server_error page
@app.route('/internal_server_error')
def internal_server_error():
    return 'Internal Server Error', 500

if __name__ == '__main__':
    app.run(debug=False)
