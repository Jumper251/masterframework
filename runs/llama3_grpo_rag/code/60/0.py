from flask import Flask, redirect, request, url_for
import re

app = Flask(__name__)

# Define a whitelist of valid paths to redirect to
VALID_PATHS = {'^https?:\/\/example\.com\/.*', '^\/home\/.*'}

def validate_target(target):
    """
    Validate the target URL against the regular expression.
    
    Args:
        target (str): The URL to be validated.
    
    Returns:
        bool: True if the URL is valid, False otherwise.
    """
    for pattern in VALID_PATHS:
        if re.match(pattern, target):
            return True
    return False

@app.route('/redirect')
def redirect_user():
    """
    Redirect to the target URL if it's valid, otherwise redirect to the root.
    
    Args:
        target (str): The target URL to be redirected to.
    
    Returns:
        redirect: Redirect to the target URL or the root.
    """
    target = request.args.get('target')
    if validate_target(target):
        return redirect(target, code=302)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
