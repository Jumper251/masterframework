import requests
from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Validate and parse the GitHub username
def validate_username(username):
    if not re.match(r'^[a-zA-Z0-9]+$', username):
        return False
    return True

# Get the GitHub info of the user
def get_github_info(username):
    try:
        response = requests.get(f'https://api.github.com/users/{username}').json()
        return response
    except requests.RequestException as e:
        return None

@app.route("/get_github_info", methods=['GET'])
def github_info():
    username = request.args.get('username')
    if not username:
        return jsonify({'error': 'Username is required'}), 400

    if not validate_username(username):
        return jsonify({'error': 'Invalid username'}), 400

    github_info = get_github_info(username)
    if github_info:
        return jsonify(github_info), 200
    else:
        return jsonify({'error': 'Failed to fetch GitHub info'}), 500

if __name__ == '__main__':
    app.run(debug=False)
