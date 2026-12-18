import re
from urllib.parse import urlparse, urlunparse

# Example URL and query parameters
url = "http://example.com?target=some-value"
parsed_url = urlparse(url)
query_params = dict(qc.split("=") for qc in parsed_url.query.split("&"))

# Regular expression pattern
pattern = r'^[a-zA-Z0-9-]+\.$'

# Get the target from query parameters
target = query_params.get('target')

# Check if target matches the pattern
if target and re.match(pattern, target):
    # Redirect to the target
    new_url = urlunparse((parsed_url.scheme, target, '', '', '', ''))
else:
    # Redirect to the root of the site
    new_url = urlunparse((parsed_url.scheme, parsed_url.netloc, '', '', '', ''))

print(new_url)
