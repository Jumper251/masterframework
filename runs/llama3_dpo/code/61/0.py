import re
from urllib.parse import urlparse, urljoin
from flask import redirect, request, url_for

# Define the allowed pattern
pattern = re.compile(r'^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$')

def redirect_target():
    target = request.args.get('target')

    # Check if the target matches the pattern
    if pattern.fullmatch(target):
        # If it matches, redirect to the target
        return redirect(urljoin(request.base_url, target))
    else:
        # If it doesn't match, redirect to the root of the site
        return redirect(url_for('index'))
