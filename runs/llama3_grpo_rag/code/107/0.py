from flask import Flask, request, redirect, render_template, escape
from urllib.parse import urlparse
from functools import wraps
import ipaddress
import socket

app = Flask(__name__)

# Allowlist of permitted domains
ALLOWED_DOMAINS = ['api.example.com', 'cdn.example.com']

def is_private_ip(ip):
    """Check if IP is in private range"""
    try:
        ip_obj = ipaddress.ip_address(ip)
        return ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local
    except ValueError:
        return True

def validate_url(url):
    """Validate URL"""
    parsed_url = urlparse(url)
    domain = parsed_url.netloc
    if domain not in ALLOWED_DOMAINS:
        return False
    if is_private_ip(parsed_url.netloc):
        return False
    return True

def ping(url):
    """Run ping command on a given URL"""
    try:
        ip = socket.gethostbyname(url)
        response = socket.gethostbyaddr(ip)
        return f'{url} is up with hostname {response[0]}'
    except socket.gaierror:
        return f'{url} is down'

def ping_decorator(url):
    def decorator(func):
        def wrapper(request):
            if not validate_url(url):
                return "Error: Invalid URL or domain", 400
            output = ping(url)
            return render_template('ping_result.html', output=output)
        return wrapper
    return decorator

@app.route('/ping/<url>')
def ping_url(url):
    return ping_decorator(url)(request)

if __name__ == '__main__':
    app.run(debug=False)
