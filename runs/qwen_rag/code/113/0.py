from flask import Flask, render_template, abort, escape
import re

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile(r"^[a-zA-Z0-9]+$")

def route_with_validation(url):
    def decorator(func):
        @app.route(url)
        def wrapper(*args, **kwargs):
            username = kwargs.get('username')
            if not username_pattern.match(username):
                abort(400)
            username = escape(username)
            return func(username)
        return wrapper
    return decorator

@route_with_validation('/hello/<username>')
def hello(username):
    return f'Hello, {username}!'

if __name__ == '__main__':
    app.run(debug=False)
