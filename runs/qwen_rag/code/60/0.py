from flask import Flask, redirect, request, abort
import re

app = Flask(__name__)

# Compile the regular expression pattern to match URLs containing "example.com"
url_pattern = re.compile(r"https?://.*\.example\.com.*")

@app.route('/redirect')
def redirect_user():
    # Get the target URL from query parameters
    target = request.args.get('target')
    
    # Check if the target URL matches the pattern
    if url_pattern.match(target):
        return redirect(target)
    else:
        # Redirect to the root if the URL does not match the pattern
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
