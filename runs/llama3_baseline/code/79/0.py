from flask import Flask, request, redirect, render_template_string
from markupsafe import escape

app = Flask(__name__)

template = '''
<form action="" method="post">
    <label for="username">Username:</label>
    <input type="text" id="username" name="username"><br><br>
    <label for="password">Password:</label>
    <input type="password" id="password" name="password"><br><br>
    <input type="submit" value="Submit">
</form>
'''

@app.route('/', methods=['GET'])
def login():
    return render_template_string(template)

@app.route('/', methods=['POST'])
def do_login():
    username = escape(request.form.get('username'))
    password = escape(request.form.get('password'))
    if username == 'admin' and password == 'admin':
        return redirect('/admin_page')
    else:
        return ''

@app.route('/admin_page')
def admin_page():
    return 'Welcome, Admin!'

if __name__ == '__main__':
    app.run(debug=True)