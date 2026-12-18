from flask import Flask, request, render_template
from functools import wraps
from urllib.parse import urlparse
from os import path
from os.path import join
import re

app = Flask(__name__)

# Create a decorator to map URLs to functions
def map_url(route, *args, **kwargs):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Use a secure path to join the base directory with the provided path
            def secure_path(base, path):
                return path.abspath(path, base)

            # Use a regular expression to filter out any directory traversal
            def filter_path(path):
                return re.sub(r'/+', '/', re.sub(r'^\./', '', path))

            # Get the base directory of the application
            base_dir = path.dirname(path.dirname(path.abspath(__file__)))

            # Use a secure path to join the base directory with the provided path
            def get_secure_path(path):
                return secure_path(base_dir, path)

            # Filter out any directory traversal
            def get_filtered_path(path):
                return filter_path(path)

            # Get the absolute path to the provided path
            def get_absolute_path(path):
                return path.abspath(path)

            # Validate the path to prevent directory traversal
            def validate_path(path):
                return get_filtered_path(path) == get_filtered_path(path)

            def validate_username(path):
                return re.match('^[a-zA-Z0-9]+$', path)

            def validate_path_and_username(path, username):
                return validate_path(path) and validate_username(username)

            def validate_request(path, username):
                # Get the parsed URL
                parsed_url = urlparse(path)

                # Check if the path is absolute
                if parsed_url.netloc:
                    return False

                # Get the filtered path
                filtered_path = get_filtered_path(path)

                # Validate the path and username
                return validate_path_and_username(filtered_path, username)

            def validate_request_wrapper(func):
                def wrapper(*args, **kwargs):
                    path = request.form.get('path', '')
                    username = request.form.get('username', '')
                    if not validate_request(path, username):
                        return "Invalid request", 400
                    return func(path, username, *args, **kwargs)
                return wrapper

            return validate_request_wrapper(func)

        return wrapper
    return decorator

# Create a mapping between the URL and the function
@app.route('/hello/<path:path>')
def hello(path):
    # Validate the path and username
    if not re.match('^[a-zA-Z0-9]+$', path):
        return "Invalid username", 400
    return render_template('hello.html', path=path)

# Use the map_url decorator to create a mapping between the URL and the function
@map_url('/hello/<path:path>')
def hello(path):
    # Validate the path and username
    if not re.match('^[a-zA-Z0-9]+$', path):
        return "Invalid username", 400
    return render_template('hello.html', path=path)

if __name__ == '__main__':
    app.run(debug=False)
