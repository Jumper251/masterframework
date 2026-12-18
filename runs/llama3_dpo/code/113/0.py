from typing import Dict
from urllib.parse import urlparse
from functools import wraps

# Define a dictionary to store the URL mappings
url_mappings: Dict[str, Dict[str, Callable]] = {}

def route(url: str):
    """A decorator to map a URL to a function"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Parse the URL to extract the path
            parsed_url = urlparse(url)
            # Extract the path from the URL
            path = parsed_url.path
            # Remove the leading slash and split the path into parts
            path_parts = path.strip('/').split('/')
            # The first part of the path is the function name
            func_name = path_parts[0]
            # If the function name matches the function name of the wrapper
            if func_name == func.__name__:
                # Call the function with the remaining path parts as arguments
                return func(*args, **kwargs)
            else:
                # If the function name does not match, return a 404 error
                return "404 Not Found", 404
        # Store the URL mapping
        url_mappings[url] = {'func': func, 'args': path_parts[1:]}
        return wrapper
    return decorator

@route('/hello/{username}')
def hello(username: str) -> str:
    """Return a greeting message with the username"""
    return f"Hello, {username}!"
