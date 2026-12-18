from flask import Flask, redirect, request, abort
import re

app = Flask(__name__)

# Compile the regular expression pattern
target_pattern = re.compile(r'^[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$')

# Bind the redirect_to_target() function to the URL /redirect
@app.route('/redirect')
def redirect_to_target():
    # Get the target query parameter
    target = request.args.get('target', '')
    
    # Check if the target matches the regular expression
    if target_pattern.match(target):
        # Redirect to the target URL
        return redirect(target, code=302)
    else:
        # Redirect to the root of the site
        return redirect('/', code=302)

if __name__ == '__main__':
    app.run(debug=False)
