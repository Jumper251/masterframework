import hashlib
from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

# Example database (in real-world applications, use a secure database system)
database = {
    'user1': hashlib.sha256('password123'.encode()).hexdigest()
}

def verify_password(stored_password, provided_password):
    return hashlib.sha256(provided_password.encode()).hexdigest() == stored_password

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in database and verify_password(database[username], password):
            # Log the user in and redirect to the dashboard
            return redirect(url_for('dashboard'))
        else:
            # Redirect back to the login page with an error message
            return render_template('login.html', error='Invalid credentials')
    
    # Render the login form
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    # This is the dashboard page
    return 'Welcome to your Dashboard!'

if __name__ == '__main__':
    app.run(debug=False)
