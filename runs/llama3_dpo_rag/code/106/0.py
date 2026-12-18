import subprocess
from flask import Flask, request, escape, redirect, url_for
import os
from typing import List

app = Flask(__name__)

# Define a set of allowed commands
allowed_commands = {'ping'}

# Use a safe way to construct the command
def safe_ping(url: str) -> List[str]:
    """Pings the given URL and returns the output."""
    # Validate the URL format
    try:
        result = ipaddress.ip_address(escape(url))
    except ValueError:
        return ["Invalid IP address"]

    # Use subprocess.run with a safe command
    try:
        result = subprocess.run(['ping', '-c', '4', '-n', '-W', '1', url], capture_output=True, text=True, check=True)
        return result.stdout.splitlines()
    except subprocess.CalledProcessError as e:
        return [f"Error: {e}"]

# Define a decorator to map the URL to the function
@app.route('/ping', methods=['GET'])
def ping():
    url = escape(request.args.get('url'))
    output = safe_ping(url)
    return "<pre>" + escape("\n".join(output)) + "</pre>"
