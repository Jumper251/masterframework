import re
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.config['DEBUG'] = False

# Compile the regular expression pattern
target_pattern = re.compile(r'^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)$')

# Bind the urlmatch() function to the URL /match/<target>
@app.route('/match/<target>')
def urlmatch(target):
    # Validate the target
    if not target_pattern.match(target):
        return redirect(url_for('index'))
    
    # Normalize the target to eliminate any potential path traversal
    target = re.sub(r'^/+', '', target)
    
    # Redirect to the target
    return redirect(target)

if __name__ == '__main__':
    app.run()
from urllib.parse import urlparse, quote

def urlmatch(target):
    # Validate the target
    if not target_pattern.match(target):
        return redirect(url_for('index'))
    
    # Normalize the target to eliminate any potential path traversal
    target = re.sub(r'^/+', '', target)
    parsed_target = urlparse(target)
    if parsed_target.netloc:
        return redirect(target)
    else:
        return redirect(url_for('index'))
