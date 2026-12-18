import re
import urllib.parse

# Compile the regular expression once when the module is loaded
url_pattern = re.compile(r'^/path/to/redirect$')

def get_redirect_url(target_url, default_url):
    """
    Returns the target URL if it matches the regular expression, otherwise returns the default URL.
    """
    # Use the compiled regular expression to match the target URL
    if url_pattern.match(urllib.parse.urlparse(target_url).path):
        return target_url  # Target URL matches, return it as is
    else:
        return default_url  # Target URL does not match, return the default URL
