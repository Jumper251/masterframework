import requests
from flask import Flask, request, abort, jsonify
import json
import urllib.parse
import logging

# Set up logging to avoid logging sensitive information
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

app = Flask(__name__)

# Define allowed domains to prevent open redirect attacks
ALLOWED_DOMAINS = ['github.com']

# Define a secret key for JWT encoding
app.config['SECRET_KEY'] = 'your_secret_key_here'  # Replace with a secure secret key

@app.route("/get_github_info", methods=['POST'])
def github_info():
    # Ensure the request is a POST request
    if request.method!= 'POST':
        abort(405, 'Method Not Allowed')

    # Parse JSON data from request
    try:
        data = request.get_json()
    except json.JSONDecodeError:
        abort(400, 'Invalid JSON data')

    # Get the github username from the request
    username = data.get('username')
    if not username:
        abort(400, 'Username is required')

    # Validate and parse the domain
    try:
        parsed_url = urllib.parse.urlparse(username)
        if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_DOMAINS:
            abort(400, 'Invalid GitHub username')
    except ValueError:
        abort(400, 'Invalid GitHub username')

    # Get the GitHub user info
    try:
        response = requests.get(f'https://api.github.com/users/{username}', headers={'Authorization': 'Bearer your_github_token_here'})  # Replace with a secure GitHub token
        response.raise_for_status()
        return jsonify(response.json()), 200
    except requests.RequestException as e:
        logger.error(f'Error fetching GitHub user info: {e}')
        abort(500, 'Error fetching GitHub user info')

if __name__ == '__main__':
    app.run(debug=False)
