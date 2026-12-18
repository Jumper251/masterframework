import re
from flask import Flask, request, redirect, abort

app = Flask(__name__)

# Compile the regular expression pattern
pattern = re.compile(r"^[a-zA-Z0-9/\.]+$")

# Define a list of trusted domains
trusted_domains = ["example.com", "example.net"]

# Define a default URL to redirect to if the target URL doesn't match
default_url = "/default-url"

# Bind the hello() function to the URL /hello/<target_url>
@app.route('/hello/<target_url>')
def hello(target_url):
    # Validate the target URL
    if not pattern.match(target_url):
        abort(400)
    
    # Parse the target URL
    parsed_url = urlparse(target_url)
    
    # Get the domain name of the target URL
    domain = parsed_url.netloc
    
    # Check if the domain is trusted
    if domain not in trusted_domains:
        abort(404)
    
    # Check if the URL is safe to redirect to
    if "localhost" in domain or "127.0.0.1" in domain:
        abort(400)
    
    # If the domain is trusted, use it as the redirect target
    redirect_url = target_url
    
    # Check if the URL is a file path
    if parsed_url.path.startswith("/"):
        # Use the default URL if the path is a file path
        redirect_url = default_url
    
    # Redirect to the target URL
    return redirect(redirect_url)

if __name__ == '__main__':
    app.run(debug=False)
