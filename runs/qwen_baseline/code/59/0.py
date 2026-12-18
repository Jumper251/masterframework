import re

# Compile the regular expression once when the module is loaded
regex = re.compile(r'^https://example\.com/path/to/match')

# Default URL to use if the target URL does not match
DEFAULT_URL = 'https://default.example.com'

def get_redirect_url(target_url):
    # Check if the target URL matches the compiled regular expression
    if regex.match(target_url):
        return target_url
    else:
        return DEFAULT_URL

# Example usage
target_url = 'https://example.com/path/to/match'
redirect_url = get_redirect_url(target_url)
print(f'Redirect URL: {redirect_url}')
