from flask import Flask, request, abort
import subprocess
import ipaddress

app = Flask(__name__)

# Allowlist of permitted domains
ALLOWED_DOMAINS = ['example.com', 'another-example.com']

def is_safe_url(url):
    try:
        parsed_url = urlparse(url)
        # Check if the scheme is either http or https
        if parsed_url.scheme not in ('http', 'https'):
            return False
        # Check if the domain is in the allowlist
        if parsed_url.netloc not in ALLOWED_DOMAINS:
            return False
        # Ensure the URL does not contain any private IP addresses
        if ipaddress.ip_address(parsed_url.hostname).is_private:
            return False
        return True
    except (ValueError, ipaddress.AddressValueError):
        return False

def safe_ping(url):
    if not is_safe_url(url):
        abort(400, description="Invalid URL")
    try:
        # Use shlex.split to safely split the command string
        result = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=False)
        return result.returncode == 0
    except Exception as e:
        app.logger.error(f"Error during ping: {e}")
        return False

@app.route('/ping/<url>')
def ping(url):
    url = request.args.get('url')
    if safe_ping(url):
        return "URL is alive"
    else:
        return "URL is not alive"

if __name__ == '__main__':
    app.run(debug=False)
