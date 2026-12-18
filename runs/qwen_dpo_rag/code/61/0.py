from flask import Flask, request, redirect, abort
import re

app = Flask(__name__)

# Compile the regular expression pattern
target_pattern = re.compile(r'^[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$')

@app.route('/')
def index():
    # Get the target query parameter
    target = request.args.get('target')
    
    if target and target_pattern.match(target):
        # Redirect to the sanitized target
        return redirect(escape(target), code=302)
    else:
        # Redirect to the root of the site
        return redirect('/', code=302)

if __name__ == '__main__':
    app.run(debug=False)
