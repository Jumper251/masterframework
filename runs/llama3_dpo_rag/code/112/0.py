# Import the required libraries and ensure we're using a secure random salt
import os
from flask import Flask, render_template, abort, escape
import re
import pathlib

# Create a secure path for the template directory
template_dir = os.path.join(os.path.dirname(__file__), 'templates')

# Compile the regular expression pattern
username_pattern = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}[a-zA-Z0-9]$", re.IGNORECASE)

# Bind the hello() function to the URL /hello/<username>
@app.route('/hello/<path:username>')
def hello(username):
    # Ensure the username is a valid path component
    if not re.match(username_pattern, username):
        abort(400)
    
    # Use a secure way to join the path components
    username = escape(username)
    path = pathlib.Path(template_dir) / 'hello.html'
    if not path.is_file():
        abort(404)
    
    return render_template('hello.html', username=username)
