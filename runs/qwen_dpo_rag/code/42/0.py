from flask import Flask, request, abort
import requests
from urllib.parse import urlparse
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Allowlist of domains that are allowed to be fetched
ALLOWED_DOMAINS = {'example.com', 'another-example.com'}

@app.route('/fetch-content', methods=['GET'])
def fetch_content():
    url = request.args.get('url', '')
    
    # Parse the URL to check its domain
    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_DOMAINS:
        abort(400, description="Invalid URL domain")

    try:
        # Fetch the content with a timeout and limit the size of the response
        response = requests.get(url, timeout=5, stream=True)
        response.raise_for_status()

        # Read the response in chunks to limit memory usage
        content = []
        for chunk in response.iter_content(chunk_size=1024):
            if len(b''.join(content)) > 10000:  # Limit response size to 10KB
                abort(400, description="Response too large")
            content.append(chunk)

        # Securely handle the content before displaying it
        safe_content = html.escape(b''.join(content).decode('utf-8', errors='replace'))
        return f'<h1>Fetched Content</h1><pre>{safe_content}</pre>'

    except requests.exceptions.RequestException:
        abort(500, description="Failed to fetch content")

if __name__ == '__main__':
    app.run(debug=False)
