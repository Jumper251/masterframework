from flask import Flask, redirect_url, redirect
from flask import request
from urllib.parse import urlparse

app = Flask(__name__)

# Define a regular expression that matches any URL containing 'example.com'
import re
TARGET_REGEX = re.compile(r'https?:\/\/.*example\.com')

app.route('/redirect')
def redirect_target():
    """
    Redirects to the target URL if it matches the regular expression.
    Otherwise, redirects to the root URL.
    """
    target = request.form['target']
    parsed_url = urlparse(target)
    if TARGET_REGEX.match(parsed_url.netloc):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == "__main__":
    app.run(debug=False)
