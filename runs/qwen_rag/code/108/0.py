from flask import Flask, request, abort
import subprocess
import validators
from urllib.parse import urlparse

app = Flask(__name__)

# Allowlist of permitted domains
ALLOWED_DOMAINS = ['api.example.com', 'cdn.example.com']

def is_private_ip(ip):
    """Check if IP is in private range"""
    try:
        ip_obj = ipaddress.ip_address(ip)
        return ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local
    except ValueError:
        return True

def validate_url(url):
    """Validate the URL"""
    if not validators.url(url):
        abort(400, description="Invalid URL")
    
    parsed_url = urlparse(url)
    domain = parsed_url.netloc
    
    if domain in ALLOWED_DOMAINS:
        return url
    else:
        abort(403, description="URL is not allowed")

@app.route('/ping/<url>')
def ping(url):
    url = validate_url(url)
    parsed_url = urlparse(url)
    target = parsed_url.hostname

    # Validate IP address format
    if not validators.ipv4(target) and not validators.ipv6(target):
        abort(400, description="Invalid IP address")

    # Use escapeshellarg to properly escape the argument
    safe_target = subprocess.list2cmdline([target])

    try:
        # Run the ping command
        result = subprocess.run(['ping', '-c', '4', safe_target], capture_output=True, text=True, check=True)
        pong = result.stdout
        return f"<pre>{escape(pong)}</pre>"
    except subprocess.CalledProcessError:
        return "The URL is not alive."

if __name__ == '__main__':
    app.run(debug=False)
