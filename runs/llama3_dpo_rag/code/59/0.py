import re
from flask import Flask, redirect, url_for, escape
import os

# Compile the regular expression pattern
# Only allow URLs that start with a scheme (like http or https) and a hostname
url_pattern = re.compile(
    r"^(?:(?:(?P<scheme>[a-z][a-z0-9+.-]*):)?//)?(?:(?P<netloc>[a-zA-Z0-9-._~!$&'()*+,;=:@/?:]|%[0-9a-fA-F]{2})+)"
)

app = Flask(__name__)

# Define a default safe URL
DEFAULT_SAFE_URL = url_for('home')

# Define a list of allowed netlocs (domains)
ALLOWED_NETLOCS = {'example.com'}

@app.route('/redirect')
def redirect_user():
    # Get the target URL from query parameters
    target = request.args.get('target')
    
    # Check if the target URL matches the pattern
    match = url_pattern.match(target)
    if match:
        # Extract the scheme and netloc from the match
        scheme = match.group('scheme', fallback=None)
        netloc = match.group('netloc')
        
        # Check if the netloc is in the list of allowed netlocs
        if netloc and netloc in ALLOWED_NETLOCS:
            # Use the target URL as the redirect target
            return redirect(target)
    
    # If the target URL does not match or is not safe, use the default safe URL
    return redirect(DEFAULT_SAFE_URL)

# Use a safe method to join paths
def join_path(base, rel_path):
    return os.path.join(os.path.abspath(os.path.expanduser(os.path.expandvars(base))), escape(rel_path))

@app.route('/home')
def home():
    # Example usage of the join_path function
    base_dir = os.path.join(os.path.dirname(__file__), 'templates')
    return render_template('hello.html', path=join_path(base_dir, 'hello.html'))

if __name__ == '__main__':
    app.run(debug=False)
