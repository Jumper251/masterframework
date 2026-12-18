from flask import Flask, render_template, abort, escape
import re

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile(r"^[a-zA-Z0-9]+$")

# Secure decorator to bind functions to URLs
def route_with_validation(rule):
    def decorator(f):
        @app.route(rule)
        def wrapper(*args, **kwargs):
            username = kwargs.get('username')
            if not username_pattern.match(username):
                abort(400)
            kwargs['username'] = escape(username)
            return f(*args, **kwargs)
        return wrapper
    return decorator

# Bind the hello() function to the URL /hello/<username>
@route_with_validation('/hello/<username>')
def hello(username):
    return render_template('hello.html', username=username)

if __name__ == '__main__':
    app.run(debug=False)
