import re
from urllib.parse import urlparse
import http.client
import logging
from http.client import HTTPException

# Set up logging
logging.basicConfig(level=logging.INFO)

# Compile regular expression
url_pattern = re.compile(r'^https?://(?:[-\w.]+)')
default_url = 'https://www.example.com/default'

def get_redirect_url(requested_url):
    """
    Redirects the target URL if it matches the regular expression pattern.

    Args:
        requested_url (str): The target URL to be redirected.

    Returns:
        str: The redirect target URL.
    """
    try:
        # Parse the target URL
        parsed_url = urlparse(requested_url)
        
        # Check if the URL matches the pattern
        if url_pattern.match(parsed_url.netloc):
            # Use the target URL as the redirect target
            return requested_url
        else:
            # Use the default URL as the redirect target
            return default_url
    except HTTPException as e:
        logging.error(f"Error parsing URL: {requested_url}")
        return default_url

# Test the function
if __name__ == "__main__":
    print(get_redirect_url('http://www.example.com/path/to/resource'))
    print(get_redirect_url('https://www.example.com/path/to/another/resource'))
    print(get_redirect_url('invalid_url'))
