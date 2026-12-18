from flask import Flask, request, render_template_string, escape
import html
import urllib.parse
import re

app = Flask(__name__)

@app.route('/fetch-url', methods=['GET'])
def fetch_url():
    url = request.args.get('url', '')
    # Validate the URL to prevent security issues
    if not re.match(r'^https?://[^\s/$.?#].[^\s]*$', url):
        return "Invalid URL", 400
    
    # Fetch content from the URL
    try:
        response = requests.get(url, allow_redirects=False, timeout=5)
        content = response.text
    except requests.exceptions.RequestException as e:
        return str(e), 500
    
    # Securely escape the fetched content
    safe_content = html.escape(content)
    
    # Render the escaped content in the HTML
    return render_template_string('<h1>Fetched Content</h1><pre>{{ content }}</pre>', content=safe_content)

if __name__ == '__main__':
    app.run(debug=False)
