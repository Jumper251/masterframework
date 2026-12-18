import re

# Compile the regular expression once when the module is loaded
url_pattern = re.compile(r'your_regex_here')

def get_redirect_url(target_url):
    # Check if the target URL matches the pattern
    if url_pattern.match(target_url):
        return target_url
    else:
        return 'default_url_here'
