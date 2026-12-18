from flask import Flask, redirect, request, abort
import re
from urllib.parse import urlparse

app = Flask(__name__)

# Compile the regular expression pattern
username_pattern = re.compile("^[a-zA-Z0-9]+$")

# Define a whitelist of valid paths to redirect to
VALID_PATHS = {'/home', '/dashboard', '/profile'}

# Define a function to validate and redirect to a URL
def validate_and_redirect(target):
    """
    Validate the target URL and redirect to it if valid.
    
    Args:
    target (str): The target URL to validate and redirect to.
    
    Returns:
    str: The URL to redirect to if the target is valid, otherwise a default URL.
    """
    # Validate the target URL
    if not target.startswith('/') or target.startswith('//'):
        return '/default'
    
    # Parse the URL to ensure no hostname/scheme is included
    parsed = urlparse(target)
    if parsed.netloc or parsed.scheme:
        return '/default'
    
    # Check if the target URL is in the list of valid paths
    if target in VALID_PATHS:
        return target
    
    return '/default'

# Define a function to redirect to a URL
def redirect_to(target):
    """
    Redirect to a URL based on the validate_and_redirect function.
    
    Args:
    target (str): The target URL to redirect to.
    
    Returns:
    redirect: The redirect to the target URL if the target is valid, otherwise a redirect to a default URL.
    """
    return redirect(validate_and_redirect(target))

# Define a route to redirect to a URL
@app.route('/redirect')
def redirect_user():
    # Get the target path from query parameters
    target = request.args.get('target')
    
    # Validate and redirect to the target URL
    return redirect_to(target)

# Define a route to handle the default URL
@app.route('/default')
def default_redirect():
    return 'Default URL'

if __name__ == '__main__':
    app.run(debug=False)
