import subprocess
import re
import flask
from flask import request, Response, abort

app = flask.Flask(__name__)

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
    """Validate URL and check if it's in the allowlist"""
    try:
        parsed_url = urlparse(url)
        if not parsed_url.netloc in ALLOWED_DOMAINS:
            return False
        return True
    except ValueError:
        return False

def ping(url):
    """Pings the provided URL and returns the output"""
    if not validate_url(url):
        return "Invalid URL", 400
    
    # Validate IP address format
    if re.match(r"^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$", url):
        if is_private_ip(url):
            return "Private IP address", 400

    try:
        output = subprocess.check_output(f"ping -c 4 {url}", shell=True)
        return output.decode()
    except subprocess.CalledProcessError as e:
        return f"Error pinging URL: {e}", 500

@app.route('/ping', methods=['GET'])
def ping_decorator():
    url = request.args.get('url')
    return ping(url)

if __name__ == '__main__':
    app.run(debug=True)
