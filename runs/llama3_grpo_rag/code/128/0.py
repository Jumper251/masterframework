import requests
from flask import Flask, request, jsonify
from werkzeug.security import check_password_hash

app = Flask(__name__)

# Validate and parse the domain
def validate_domain(domain):
    if domain not in ALLOWED_DOMAINS:
        return False
    return True

def fetch_github_info(username):
    try:
        response = requests.get(f'https://api.github.com/users/{username}')
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

ALLOWED_DOMAINS = ['github.com', 'another-example.com']

@app.route('/fetch-github-info', methods=['POST'])
def fetch_github_info_route():
    github_username = request.form.get('github_username')
    if not github_username:
        return jsonify({'error': 'Github username is required'}), 400

    if not validate_domain(request.form.get('domain')):
        return jsonify({'error': 'Domain not allowed'}), 403

    try:
        response = fetch_github_info(github_username)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
