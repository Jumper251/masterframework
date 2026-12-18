import subprocess
from typing import Dict
from urllib.parse import urlparse
from functools import wraps

# Define a decorator to specify the URL for the ping function
def ping_url(url_path: str):
    def decorator(func):
        @wraps(func)
        def wrapper(request: Dict, *args, **kwargs):
            # Extract the full URL from the request
            url = request.get('URL', request.get('url'))
            if not url:
                raise ValueError("URL is required")

            # Extract the netloc from the URL
            netloc = urlparse(url).netloc

            # Run the ping command and capture the output
            output = subprocess.check_output(['ping', '-c', '1', netloc]).decode('utf-8')

            # Call the original function and return the output
            return func(request, output, *args, **kwargs)
        return wrapper
    return decorator

# Example usage
@ping_url('/ping')
def ping(request, output, *args, **kwargs):
    return {'output': output}

# Example usage
request = {'URL': 'https://www.example.com'}
result = ping(request, None, None)
print(result['output'])
