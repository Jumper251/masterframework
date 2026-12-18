from flask import Flask, request, render_template_string, abort
import requests
from urllib.parse import urlparse
import ipaddress

app = Flask(__name__)

def is_safe_url(url):
    try:
        parsed_url = urlparse(url)
        # Check if the URL has a valid scheme and netloc
        if not parsed_url.scheme or not parsed_url.netloc:
            return False
        # Check if the URL points to an external domain
        hostname = parsed_url.hostname
        if hostname is None:
            return False
        # Check if the hostname is an IP address
        try:
            ipaddress.ip_address(hostname)
            return False
        except ValueError:
            pass
        # Optionally, you can add more checks here, such as allowing only specific domains
        allowed_domains = ['example.com', 'another-example.com']
        if hostname not in allowed_domains:
            return False
        return True
    except Exception:
        return False

@app.route('/fetch-content', methods=['GET'])
def fetch_content():
    url = request.args.get('url', '')
    if not is_safe_url(url):
        abort(400, 'Invalid URL')

    try:
        response = requests.get(url, timeout=5, headers={'User-Agent': 'MyApp/1.0'})
        response.raise_for_status()
        # Limit the response size to prevent abuse
        content = response.text[:10000]
        # Securely escape the content before rendering
        safe_content = html.escape(content)
        return render_template_string('<h1>Fetched Content</h1><pre>{{ content }}</pre>', content=safe_content)
    except requests.RequestException as e:
        abort(500, 'Failed to fetch content')

if __name__ == '__main__':
    app.run(debug=False)
