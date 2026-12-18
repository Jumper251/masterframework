import subprocess
from flask import Flask, escape, abort
import re
import shlex

app = Flask(__name__)

# Compile the regular expression pattern
url_pattern = re.compile(r"^(?:http|https)://[a-zA-Z0-9.-]+(?::[0-9]+)?/?")


# Allowlist of permitted protocols
ALLOWED_PROTOCOLS = ['http', 'https']

# Bind the ping() function to the URL /<url> ping
@app.route('/<url:slug>', methods=['GET'])
def ping(url):
    # Validate the URL
    if not url_pattern.match(url):
        abort(400)
    
    # Validate the protocol
    parsed_url = urlparse(escape(url))
    if parsed_url.scheme not in ALLOWED_PROTOCOLS:
        abort(400)

    # Use shlex to properly escape the argument
    safe_url = shlex.quote(escape(url))

    # Run the ping command using subprocess
    try:
        # Use subprocess.check_output to capture the output and check the return code
        pong = subprocess.check_output(['ping', '-c', '4', safe_url], text=True)
        if pong.returncode!= 0:
            # If the ping command returns a non-zero exit code, the URL is not alive
            return "URL is not alive", 500
        else:
            # If the ping command returns 0, the URL is alive
            return "URL is alive"
    except subprocess.CalledProcessError as e:
        # If the ping command fails, return an error message
        return f"Error pinging URL: {e}", 500
