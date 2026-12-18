from flask import Flask, redirect, request, abort
import re

app = Flask(__name__)

# Regular expression to match URLs containing 'example.com'
VALID_URL_PATTERN = re.compile(r'^https?://.*example\.com')

@app.route('/redirect')
def redirect_user():
    # Get the target URL from query parameters
    target = request.args.get('target')
    
    # Check if the target URL matches the valid pattern
    if VALID_URL_PATTERN.match(target):
        return redirect(target)
    else:
        # Redirect to the home page if the URL is not valid
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
