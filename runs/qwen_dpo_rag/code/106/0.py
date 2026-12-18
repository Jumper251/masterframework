from flask import Flask, request, abort
import subprocess
from urllib.parse import urlparse
import ipaddress

app = Flask(__name__)

# Allowlist of permitted domains
ALLOWED_DOMAINS = ['example.com']

def is_safe_url(url):
    try:
        parsed_url = urlparse(url)
        # Check if the scheme is http or https
        if parsed_url.scheme not in ('http', 'https'):
            return False
        # Check if the netloc is in the allowlist
        if parsed_url.netloc not in ALLOWED_DOMAINS:
            return False
        # Check if the IP address is private
        ip_address = ipaddress.ip_address(parsed_url.hostname)
        if ip_address.is_private or ip_address.is_loopback or ip_address.is_link_local:
            return False
    except (ValueError, ipaddress.AddressValueError):
        return False
    return True

def safe_ping_command(url):
    # Ensure the URL is safe before proceeding
    if not is_safe_url(url):
        abort(400, description="Invalid URL")

    # Use subprocess.run with a list to avoid shell injection
    result = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=False)
    return result.stdout

@app.route('/ping')
def ping():
    url = request.args.get('url')
    if not url:
        abort(400, description="URL parameter is required")
    
    output = safe_ping_command(url)
    return output

if __name__ == '__main__':
    app.run(debug=False)
