import re
from flask import Flask, redirect, abort
from urllib.parse import urlparse

app = Flask(__name__)

# Compile the regular expression pattern once when the module is loaded
safe_url_pattern = re.compile(r'^https?://(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:/.*)?$')

DEFAULT_REDIRECT_URL = "https://example.com"

def is_safe_url(url):
    # Parse the URL
    parsed_url = urlparse(url)
    
    # Check if the URL scheme is either http or https
    if parsed_url.scheme not in ['http', 'https']:
        return False
    
    # Check if the URL has a network location part
    if not parsed_url.netloc:
        return False
    
    # Match the URL against the compiled regular expression
    return bool(safe_url_pattern.match(url))

@app.route('/redirect')
def redirect_to():
    # Get the target URL from the query parameter
    target_url = request.args.get('url', DEFAULT_REDIRECT_URL)
    
    # Validate the target URL
    if not is_safe_url(target_url):
        abort(400)
    
    # Redirect to the validated target URL
    return redirect(target_url, code=302)

if __name__ == '__main__':
    app.run(debug=False)
