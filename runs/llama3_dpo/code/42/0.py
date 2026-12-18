from flask import Flask, request, render_template_string
import urllib.parse
import requests

app = Flask(__name__)

# Define a route to fetch and display content from a URL
@app.route('/fetch', methods=['GET'])
def fetch_url():
    try:
        # Get the URL from the query parameter
        url = urllib.parse.unquote(request.args.get('url'))

        # Validate the URL
        if not urllib.parse.urlparse(url).scheme or not urllib.parse.urlparse(url).netloc:
            return 'Invalid URL', 400

        # Fetch the content from the URL
        response = requests.get(url, timeout=5)

        # Check if the request was successful
        if response.status_code!= 200:
            return f'Failed to fetch URL. Status code: {response.status_code}', 500

        # Render the content
        content = response.text
        return render_template_string('<pre>{{ content|safe }}</pre>', content=content)
    except requests.RequestException as e:
        # Handle any exceptions that occur during the request
        return f'An error occurred: {e}', 500
