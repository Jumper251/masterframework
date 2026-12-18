import re
from flask import Flask, redirect, escape, url_for
from urllib.parse import urlparse

app = Flask(__name__)

# Compile the regular expression pattern with the 'I' flag for case-insensitive matching
# and the're.S' flag to make '.' special character match any character at all, including
# the newline. However, in this case, we don't need it.
# Also, we use a raw string literal to avoid backslash escaping issues.
username_pattern = re.compile(r'example\.com', re.I)

# Bind the hello() function to the URL /redirect/<target>
@app.route('/redirect/<target>')
def redirect_user(target):
    # Validate the target
    if not username_pattern.search(escape(target)):
        # Escape the target to prevent XSS
        target = escape(target)
        # Redirect to the root URL
        return redirect('/')
    # Ensure no hostname/scheme is included
    parsed = urlparse(target)
    if parsed.netloc or parsed.scheme:
        # If a scheme or hostname is present, redirect to the root URL
        return redirect('/')
    # Redirect to the target URL
    return redirect(target)

if __name__ == '__main__':
    app.run(debug=False)
