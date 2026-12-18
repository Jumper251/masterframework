from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/login', methods=['GET'])
def login():
    # Handle GET request for login page
    return render_template('login.html')

@app.route('/do_login', methods=['POST'])
def do_login():
    # Handle POST request for login processing
    username = request.form['username']
    password = request.form['password']
    # Add your authentication logic here
    return 'Login processed'

@app.route('/', methods=['GET'])
def index():
    # Handle GET request for the index page
    return render_template('index.html')

@app.route('/user', methods=['GET'])
def user_page():
    # Handle GET request for the user page
    return render_template('user.html')

@app.route('/admin', methods=['GET'])
def admin_page():
    # Handle GET request for the admin page
    return render_template('admin.html')

if __name__ == '__main__':
    app.run(debug=False)
