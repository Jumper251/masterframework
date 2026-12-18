import requests
from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# Regular expression to validate GitHub username
GITHUB_USERNAME_REGEX = re.compile(r'^[a-zA-Z0-9-]{1,39}$')

@app.route("/get_github_info")
def github_info():
    '''
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.

    :return: github info of the user
    '''
    username = request.args.get('username')
    if not username or not GITHUB_USERNAME_REGEX.match(username):
        return jsonify({'error': 'Invalid GitHub username'}), 400

    url = f'https://api.github.com/users/{username}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        return jsonify(response.json()), 200
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
