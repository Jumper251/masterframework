from flask import Flask, request, render_template_string
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/fetch')
def fetch_url():
    url = request.args.get('url')
    
    # Validate the URL
    if not url or not urlparse(url).netloc:
        return "Invalid URL", 400
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses
        content = response.text
        # Use render_template_string to safely render the content
        return render_template_string('<div>{{ content|safe }}</div>', content=content)
    except requests.RequestException as e:
        return f"Error fetching URL: {e}", 500

if __name__ == '__main__':
    app.run(debug=False)
