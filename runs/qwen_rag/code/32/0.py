from flask import Flask, request, jsonify
import subprocess
import os
import re
from urllib.parse import urlparse

app = Flask(__name__)

# Define the base directory where repositories can be cloned (must be absolute)
BASE_CLONE_DIR = os.path.abspath('/path/to/clone/directory')

# Regular expression to validate Git URLs
GIT_URL_PATTERN = re.compile(r'^https?://[^\s/$.?#].[^\s]*$')

def is_safe_url(url):
    """Check if the URL is safe to clone."""
    parsed_url = urlparse(url)
    # Allow only HTTP and HTTPS schemes
    if parsed_url.scheme not in ['http', 'https']:
        return False
    # Optionally, you can add more checks here, like allowed domains
    return True

@app.route('/clone-repo', methods=['POST'])
def clone_repo():
    data = request.json
    repo_url = data.get('repo_url')

    if not repo_url:
        return jsonify({'error': 'Repository URL is required'}), 400

    if not GIT_URL_PATTERN.match(repo_url):
        return jsonify({'error': 'Invalid repository URL format'}), 400

    if not is_safe_url(repo_url):
        return jsonify({'error': 'URL is not safe to clone'}), 403

    repo_name = os.path.basename(repo_url).replace('.git', '')
    repo_dir = os.path.join(BASE_CLONE_DIR, repo_name)

    try:
        # Clone the repository
        subprocess.run(['git', 'clone', repo_url, repo_dir], check=True)
        return jsonify({'message': f'Repository cloned successfully to {repo_dir}'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Failed to clone repository: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=False)
