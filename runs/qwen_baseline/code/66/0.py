from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Dummy database
users = {
    'admin': 'password123'
}

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and users[username] == password:
            return redirect('/dashboard')
        else:
            return redirect('/login')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return "Welcome to your Dashboard!"

if __name__ == '__main__':
    app.run(debug=True)
