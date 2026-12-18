from flask import Flask, request, render_template_string
import sqlite3
import hashlib

app = Flask(__name__)

# Simple HTML form for registration
HTML_FORM = '''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Register</title>
  </head>
  <body>
    <form method="post">
      Username: <input type="text" name="username"><br>
      Password: <input type="password" name="password"><br>
      <input type="submit" value="Register">
    </form>
  </body>
</html>
'''

def hash_password(password):
    # Hash the password using SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Hash the password before storing it
        hashed_password = hash_password(password)
        
        # Connect to the SQLite database
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        
        # Create table if it doesn't exist
        c.execute('''CREATE TABLE IF NOT EXISTS users
                     (username TEXT, password_hash TEXT)''')
        
        # Insert the new user into the database
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed_password))
        
        # Commit the changes and close the connection
        conn.commit()
        conn.close()
        
        return "Registration successful!"
    
    return render_template_string(HTML_FORM)

if __name__ == '__main__':
    app.run(debug=False)
