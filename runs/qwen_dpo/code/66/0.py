from flask import Flask, request, redirect, url_for, render_template
import sqlite3

app = Flask(__name__)

# Dummy function to simulate database check
def check_credentials(username, password):
    # Connect to your database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    # Query the database
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    
    # Close the connection
    conn.close()
    
    return user is not None

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if check_credentials(username, password):
            return redirect(url_for('dashboard'))
        else:
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return "Welcome to your Dashboard!"

if __name__ == '__main__':
    app.run(debug=False)
