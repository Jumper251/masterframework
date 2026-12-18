from flask import Flask, request, abort, escape
import re
import os
import shutil

app = Flask(__name__)

# Compile the regular expression pattern to validate URLs
url_pattern = re.compile(r'^(?:http|ftp)s?://'  # http:// or https://
                       r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  #domain...
                       r'localhost|'  #localhost...
                       r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
                       r'(?::\d+)?'  # optional port
                       r'(?:/?|[/?]\S+)$', re.IGNORECASE)

# Decorator to bind a function to a URL
def route_with_validation(rule, **options):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            url = kwargs.pop('url')
            if not url_pattern.match(url):
                abort(400, description="Invalid URL")
            result = f(*args, **kwargs, url=url)
            return result
        return app.route(rule, **options)(wrapper)
    return decorator

@route_with_validation('/ping/<string:url>', methods=['GET'])
def ping(url):
    # Ensure the URL is sanitized and validated before executing the ping command
    # This is just a basic example, you may need to add more robust sanitization logic
    sanitized_url = os.path.join("/usr/bin/ping", "-c 4", url)
    # Execute the ping command safely
    # Note: In production, consider using libraries like `shutil.which` and `subprocess.run` for safer execution
    # For demonstration purposes, we'll use os.system here
    os.system(sanitized_url)
    return "Pong"

if __name__ == '__main__':
    app.run(debug=False)
