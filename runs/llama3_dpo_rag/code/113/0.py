from flask import Flask, render_template, abort, escape
import os
import pathlib
from functools import wraps

app = Flask(__name__)

# Define a safe path resolver that joins the given path with the application root directory
def safe_path_resolver(path):
    """Resolve a path relative to the application root directory."""
    return os.path.abspath(os.path.join(app.root_path, path))

# Define a decorator that securely resolves the URL to a function
def secure_route(path):
    """Decorator to secure a route by checking the path for security vulnerabilities."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Resolve the path to a safe path
            safe_path = safe_path_resolver(path)
            # Check if the path is a directory or a file
            if not pathlib.Path(safe_path).is_file():
                abort(404)
            # Call the original function
            return func(safe_path, *args, **kwargs)
        return wrapper
    return decorator

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9_\-]+$", re.IGNORECASE)

# Define the secure route for /hello/<username>
@app.route('/hello/<username>')
@secure_route('/')
@escape
def hello(username):
    # Validate the username
    if not username_pattern.match(username):
        abort(400)
    # Resolve the path to a safe path
    safe_path = safe_path_resolver('hello_templates/' + username + '.html')
    return render_template(safe_path, username=username)

if __name__ == '__main__':
    app.run(debug=False)
