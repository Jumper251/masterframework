from flask import Flask, redirect, url_for, escape
import re

app = Flask(__name__)

# Regular expression to match URLs containing 'example.com'
regex = re.compile(r'.*example\.com.*')

@app.before_request
def check_target():
    target = escape(request.path)
    if regex.fullmatch(target):
        return redirect(target)
    else:
        return redirect(url_for('index'))

@app.route('/')
def index():
    return 'Welcome to the index page'
