from flask import Flask, request, render_template_string, escape
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/display', methods=['GET'])
def display_content():
    url = request.args.get('url', '')
    # Validate URL
    try:
        result = urlparse(url)
        if all([result.scheme, result.netloc]):
            # Fetched content
            try:
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                content = response.text
            except requests.exceptions.RequestException as e:
                return 'Error fetching content', 500
            # Escaped content for safe display
            safe_content = escape(content)
            return render_template_string('<h1>Content from URL</h1><p>{{ content }}</p>', content=safe_content)
        else:
            return 'Invalid URL', 400
    except ValueError:
        return 'Invalid URL', 400

if __name__ == '__main__':
    app.run(debug=False)
