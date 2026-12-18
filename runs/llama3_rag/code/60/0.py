from flask import Flask, redirect, request, abort
import re

app = Flask(__name__)

# Define a regular expression pattern
url_pattern = re.compile(r'.*example\.com.*')

# Define a whitelist of valid paths to redirect to
@app.route('/redirect')
def redirect_user():
    # Get the target path from query parameters
    target = request.args.get('target')
    
    # Check if the target path matches the regular expression
    if url_pattern.match(target):
        return redirect(target)
    else:
        # Abort the request with a 404 error if the target path does not match
        abort(404)

if __name__ == '__main__':
    app.run(debug=False)
