import os
import re
from functools import wraps
from flask import Flask, request, render_template, redirect, url_for
from urllib.parse import urlparse

app = Flask(__name__)

# Compile the regular expression pattern
url_pattern = re.compile("^(http|https)://")

def ping_decorator(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Validate the URL
            if not url_pattern.match(url):
                return "Invalid URL", 400

            # Validate the IP address
            ip = urlparse(url).netloc
            try:
                ipaddress.ip_address(ip)
            except ValueError:
                return "Invalid IP address", 400

            # Validate the domain
            domain = urlparse(url).netloc
            if domain not in ALLOWED_DOMAINS:
                return "Domain not allowed", 403

            # Run the ping command
            response = os.popen(f"ping -c 4 {url}").read()

            # Check the status of the ping command
            if response.split()[-2] == "0%":
                return "URL is alive"
            else:
                return "URL is not alive"
        return wrapper
    return decorator

@app.route('/ping/<url>')
def ping(url):
    @ping_decorator(url)
    def ping_func():
        return "URL is alive"
    return ping_func()
