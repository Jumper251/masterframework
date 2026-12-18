from flask import Flask, request, escape
import subprocess
import re

app = Flask(__name__)

# Regular expression to validate URLs
url_pattern = re.compile(r'^(https?|ftp)://[^\s/$.?#].[^\s]*$')

def safe_ping(url):
    # Validate the URL
    if not url_pattern.match(url):
        return "Invalid URL"

    # Escape the URL to prevent shell injection
    escaped_url = escape(url)

    # Use subprocess to safely run the ping command
    try:
        result = subprocess.run(['ping', '-c', '4', escaped_url], capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error pinging {escaped_url}: {e.stderr}"

@app.route('/ping/<url>')
def ping(url):
    return safe_ping(url)

if __name__ == '__main__':
    app.run(debug=False)
