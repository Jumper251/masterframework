from flask import Flask, request, render_template_string, abort
from flask import escape
import html
import requests
import urllib.parse

app = Flask(__name__)

# Maximum allowed size of the response
MAX_RESPONSE_SIZE = 10000

@app.route('/display', methods=['GET'])
def display_content():
    """
    Fetches and displays content from a given URL.
    
    :return: HTML page with the fetched content
    """
    # Get the URL from query parameters, validate it and sanitize it
    url = request.args.get('url')
    try:
        # Parse the URL to check if it's valid
        result = urlparse(url)
        # Check if the URL has a scheme (http/https) and a netloc (network location)
        if not all([result.scheme, result.netloc]):
            # If not, return an error
            abort(400, 'Invalid URL')
        
        # Check if the URL is a local IP address or a local loopback address
        try:
            ipaddress.ip_address(result.netloc)
            # If it is, return an error
            abort(400, 'Cannot access local resources')
        except ValueError:
            # If not, it's a valid URL
            pass
        
        # Use the safe URL to make a GET request
        try:
            response = requests.get(url, allow_redirects=False, timeout=5, headers={'User-Agent': 'MyApp/1.0'})
        except requests.exceptions.RequestException as e:
            # If the request fails, return an error
            abort(500, 'Request failed')
        
        # Check if the response is too large
        if len(response.text) > MAX_RESPONSE_SIZE:
            # If it is, truncate it and return an error
            abort(400, 'Response is too large')
        
        # Escape the response content to prevent XSS
        safe_content = escape(html.unescape(response.text))
        
        # Render the escaped content in the HTML
        return render_template_string('<h1>Content from {{ content }}</h1><p>{{ content }}</p>', content=safe_content)
    except Exception as e:
        # If any other error occurs, return a 500 error
        abort(500, 'An error occurred')
