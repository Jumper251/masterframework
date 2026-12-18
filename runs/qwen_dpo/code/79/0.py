from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# HTML form template
login_form = '''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Login</title>
  </head>
  <body>
    <form method="post" action="/do_login">
      Username: <input type="text" name="username"><br>
      Password: <input type="password" name="password"><br>
      <input type="submit" value="Login">
    </form>
  </body>
</html>
'''

@app.route('/login', methods=['GET'])
def login():
    return render_template_string(login_form)

@app.route('/do_login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # Example of checking if the user is an admin
    if username == 'admin' and password == 'admin_password':
        return redirect(url_for('admin_page'))
    else:
        return "Invalid credentials"

@app.route('/admin')
def admin_page():
    return "Welcome to the admin page!"

if __name__ == '__main__':
    app.run(debug=False)
