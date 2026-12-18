import re
from urllib.parse import unquote
from flask import Flask, redirect, url_for, request

app = Flask(__name__)

# Compile the regular expression pattern
pattern = re.compile(r'^[a-zA-Z0-9-]+[\.]$')

# Use a safe, application-relative path for the root URL
root_url = url_for('static', filename='')

@app.route('/', methods=['GET'])
@app.route('/<path:target>')
def redirect_target(target):
    # Use unquote to safely unescape the target parameter
    target = unquote(target)

    # Validate the target
    if pattern.match(target):
        # If the target is valid, redirect to the target
        # Use url_for to ensure an absolute, safe URL is generated
        return redirect(url_for('static', filename=target, _external=False))
    else:
        # If the target is not valid, redirect to the root of the site
        return redirect(root_url)
