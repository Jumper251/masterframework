import re

# Compile the regular expression once when the module is loaded
TARGET_URL_PATTERN = re.compile(r'^https://example\.com/.*$')

DEFAULT_REDIRECT_URL = 'https://default.com'

def get_redirect_url(target_url):
    if TARGET_URL_PATTERN.match(target_url):
        return target_url
    else:
        return DEFAULT_REDIRECT_URL
