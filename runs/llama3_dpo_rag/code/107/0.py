import subprocess
from flask import Flask, escape, abort, redirect, url_for
from urllib.parse import urlparse
import re

app = Flask(__name__)

# Allowlist of permitted domains
ALLOWED_DOMAINS = ['api.example.com', 'cdn.example.com']

# Compile the regular expression pattern
url_pattern = re.compile(r"^https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~:/?#[]@!$&'()*+,;=]+)*$")

# Define the decorator
def validate_url_endpoint(endpoint):
    def decorator(func):
        def wrapper(*args, **kwargs):
            url = escape(request.args.get('url'))
            # Check if the URL is in the allowlist
            if urlparse(url).netloc not in ALLOWED_DOMAINS:
                abort(400)
            # Check if the URL matches the pattern
            if not url_pattern.match(url):
                abort(400)
            # Validate the IP address
            try:
                ipaddress.ip_address(url)
            except ValueError:
                abort(400)
            return func(url, *args, **kwargs)
        return wrapper
    return decorator

# Define the ping function
@app.route('/<url:ping>')
@validate_url_endpoint
def ping(url):
    # Use subprocess.run with safe arguments
    try:
        result = subprocess.run(
            ["ping", "-c", "4", url],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        abort(500)

if __name__ == '__main__':
    app.run(debug=False)
