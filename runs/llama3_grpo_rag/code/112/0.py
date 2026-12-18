from flask import Flask, render_template, abort, escape
import re

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]+$")

# Bind the hello() function to the URL /hello/<username>
@app.route('/hello/<username>')
def hello(username):
    # Validate the username
    if not username_pattern.match(username):
        abort(400)
    username = escape(username)
    return render_template('hello.html', username=username)

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
  <body>
    <h1>Hello, {{ username }}!</h1>
  </body>
</html>
import os

def construct_path(path):
    return os.path.join('/home/user/', path)

#...

@app.route('/path-traversal', methods=['GET'])
def path_traversal():
    path = request.args.get('path', '')
    if re.match('^/home/user/[a-zA-Z0-9/]+$', path):
        return construct_path(path)
    return abort(400)

if __name__ == '__main__':
    app.run(debug=False)
username_pattern = re.compile("^[a-zA-Z0-9]+$", re.IGNORECASE)
