from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/login', methods=['GET'])
def login():
    return '''
        <form method="post" action="/do_login">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/do_login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    
    # Check if the user is an admin (this should be replaced with your actual authentication logic)
    if username == 'admin' and password == 'admin123':
        return redirect(url_for('admin_page'))
    
    return "Invalid credentials"

@app.route('/admin_page')
def admin_page():
    return "Welcome to the admin page!"

if __name__ == '__main__':
    app.run(debug=False)
