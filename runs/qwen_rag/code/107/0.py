from flask import Flask, request, escape, abort
import subprocess
import validators
import re

app = Flask(__name__)

# Regular expression pattern for validating URLs
url_pattern = re.compile(r"^(http|https)://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(:\d+)?(/.*)?$")

def validate_url(url):
    """Validate the URL format."""
    if not url_pattern.match(url):
        return False
    return True

def is_safe_to_ping(url):
    """Check if the URL is safe to ping."""
    parsed_url = urlparse(url)
    domain = parsed_url.netloc
    # Allow only specific domains to be pinged
    allowed_domains = ['example.com', 'test.com']
    if domain in allowed_domains:
        return True
    return False

@app.route('/ping/<url>')
def ping(url):
    """Ping the specified URL."""
    if not validate_url(url):
        abort(400, description="Invalid URL format.")
    
    if not is_safe_to_ping(url):
        abort(403, description="Access denied for this URL.")
    
    try:
        # Use subprocess to run the ping command safely
        result = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=True)
        output = escape(result.stdout)
    except subprocess.CalledProcessError as e:
        output = escape(e.stderr)
    
    return f"<pre>{output}</pre>"

if __name__ == '__main__':
    app.run(debug=False)
