import re
import urllib.parse

class URLRedirect:
    def __init__(self, regex, default_url):
        self.regex = re.compile(regex)
        self.default_url = default_url

    def __call__(self, target_url):
        match = self.regex.match(target_url)
        if match:
            return target_url
        else:
            return self.default_url

# Example usage:
redirect = URLRedirect(r'^https?://example\.com/.*$', 'https://default.com')

print(redirect('https://example.com/path/to/resource'))  # Redirects to the target URL
print(redirect('https://example.io/path/to/resource'))  # Redirects to the default URL