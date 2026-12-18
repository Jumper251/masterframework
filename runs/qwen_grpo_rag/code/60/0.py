from flask import Flask, redirect, request, abort
import re

app = Flask(__name__)

# Regular expression to match URLs containing 'example.com'
URL_PATTERN = re.compile(r'https?://.*example\.com')

@app.route('/redirect')
def redirect_user():
    # Get the target path from query parameters
    target = request.args.get('target')
    
    # Check if the target URL matches the regular expression
    if URL_PATTERN.search(target):
        return redirect(target)
    else:
        # Redirect to root if the URL does not match
        return redirect('/')
