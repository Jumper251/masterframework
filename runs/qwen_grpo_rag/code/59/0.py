from flask import Flask, redirect, url_for
import re

app = Flask(__name__)

# Compile the regular expression pattern
redirect_pattern = re.compile(r'^https?://(?:www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?$')

# Define the default URL
default_url = 'https://www.example.com'

# Bind the redirect_to() function to the URL /redirect
@app.route('/redirect/<path:url>', methods=['GET'])
def redirect_to(url):
    # Validate the URL using the compiled regex pattern
    if redirect_pattern.match(url):
        # Redirect to the validated URL
        return redirect(url, code=302)
    else:
        # Redirect to the default URL
        return redirect(default_url, code=302)

if __name__ == '__main__':
    app.run(debug=False)
