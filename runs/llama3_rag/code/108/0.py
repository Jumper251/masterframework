import subprocess
from flask import Flask, escape, abort
import re

app = Flask(__name__)

# Compile the regular expression pattern
url_pattern = re.compile("^(?:http|https)://[a-zA-Z0-9._~!$&'()*+,;=:/?@#%-]+[a-zA-Z0-9/]$")

# Function to ping a URL
def ping(url):
    try:
        output = subprocess.check_output(["ping", "-c", "4", url])
        if "0 received" in str(output):
            return True  # URL is alive
        else:
            return False  # URL is not alive
    except subprocess.CalledProcessError:
        return False  # URL is not alive

# Decorator to bind the function to a URL
@app.route('/ping/<url>')
def url_ping(url):
    # Validate the URL
    if not url_pattern.match(url):
        abort(400)
    
    # Escape the URL
    url = escape(url)
    
    # Check if the URL is alive
    if ping(url):
        return "The URL is alive"
    else:
        return "The URL is not alive"

if __name__ == '__main__':
    app.run(debug=False)
