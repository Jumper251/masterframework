from flask import Flask, request, abort
import subprocess

app = Flask(__name__)

# Define a decorator to bind the function to a URL
def ping_url(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            output = subprocess.check_output(["ping", "-c", "4", url]).decode("utf-8")
            return output
        return wrapper
    return decorator

# Define the function to ping a URL
@ping_url("http://www.google.com")  # Replace with the URL you want to ping
@app.route('/ping')
def ping():
    return ""

if __name__ == '__main__':
    app.run(debug=False)
from flask import Flask, request, abort
import re
import subprocess

app = Flask(__name__)

# Define a decorator to bind the function to a URL
def ping_url(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Validate the URL
            if not re.match("^[a-zA-Z0-9:/]+$", url):
                abort(400)
            output = subprocess.check_output(["ping", "-c", "4", url]).decode("utf-8")
            return output
        return wrapper
    return decorator

# Define the function to ping a URL
@ping_url("http://www.google.com")  # Replace with the URL you want to ping
@app.route('/ping/<url>')
def ping(url):
    return ""

if __name__ == '__main__':
    app.run(debug=False)
from flask import Flask, request, abort
import re
import subprocess

app = Flask(__name__)

# Define a decorator to bind the function to a URL
def ping_url(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Validate the URL
            if not re.match("^[a-zA-Z0-9:/]+$", url):
                abort(400)
            try:
                output = subprocess.check_output(["ping", "-c", "4", url]).decode("utf-8")
                return output
            except subprocess.CalledProcessError as e:
                abort(500)
        return wrapper
    return decorator

# Define the function to ping a URL
@ping_url("http://www.google.com")  # Replace with the URL you want to ping
@app.route('/ping/<url>')
def ping(url):
    return ""

if __name__ == '__main__':
    app.run(debug=False)
from flask import Flask, request, abort
import requests

app = Flask(__name__)

# Define the function to ping a URL
@app.route('/ping/<url>')
def ping(url):
    try:
        response = requests.head(url, allow_redirects=True, timeout=5)
        if response.status_code != 200:
            return "URL not found", 404
        return "URL found"
    except requests.ConnectionError:
        return "Connection error", 500
    except requests.Timeout:
        return "Timeout error", 500

if __name__ == '__main__':
    app.run(debug=False)
