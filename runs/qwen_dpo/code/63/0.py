from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Dummy database representation
users_db = {
    'user1': 'password1',
    'user2': 'password2'
}

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check if the username and password exist in the database
        if username in users_db and users_db[username] == password:
            return redirect('/home')
        else:
            return redirect('/login')
    
    return render_template('login.html')

@app.route('/home')
def home():
    return "Welcome to the Home Page!"

if __name__ == '__main__':
    app.run(debug=False)
