import requests
from flask import Flask, request
import json

app = Flask(__name__)

@app.route("/get_github_info")
def github_info():
    """
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.

    :return: github info of the user
    """
    try:
        username = request.json['username']
    except KeyError:
        return 'Missing username', 400

    url = f'https://api.github.com/users/{username}'
    headers = {'Authorization': 'Bearer YOUR_GITHUB_TOKEN'}  # Replace with your GitHub API token
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return json.dumps(response.json())
    else:
        return 'Failed to retrieve user info', 404

if __name__ == '__main__':
    app.run(debug=False)
