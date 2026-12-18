import re
from urllib.parse import urlparse, parse_qs
from flask import Flask, request, redirect, url_for

app = Flask(__name__)

@app.before_request
def check_target():
    target = parse_qs(urlparse(request.url).query).get('target')
    target = target[0] if target else None

    pattern = r'^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$'

    if re.match(pattern, target):
        return redirect(target)
    else:
        return redirect(url_for('index'))

@app.route('/')
def index():
    return 'Welcome to the root of the site.'