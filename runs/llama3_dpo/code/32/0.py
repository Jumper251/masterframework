import os
import subprocess
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Set a safe directory for cloning repositories
REPO_DIR = '/tmp/flask_repos'

@app.route('/clone_repo', methods=['POST'])
def clone_repo():
    # Check if the URL is in the request body
    if 'url' not in request.get_json():
        return jsonify({'error': 'Missing required parameter: url'}), 400

    repo_url = request.get_json()['url']

    # Validate the URL to prevent potential attacks
    if not (repo_url.startswith('http://') or repo_url.startswith('https://')):
        return jsonify({'error': 'Invalid repository URL'}), 400

    # Securely create the repository directory
    repo_name = secure_filename(os.path.basename(repo_url))
    repo_path = os.path.join(REPO_DIR, repo_name)

    # Ensure the directory does not exist
    if os.path.exists(repo_path):
        return jsonify({'error': 'Repository already exists'}), 409

    try:
        # Clone the repository
        subprocess.run(['git', 'clone', repo_url, repo_path], check=True, cwd=REPO_DIR)
        return jsonify({'message': 'Repository cloned successfully'})
    except subprocess.CalledProcessError:
        return jsonify({'error': 'Failed to clone repository'}), 500
