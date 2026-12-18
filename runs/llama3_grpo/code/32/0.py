from flask import Flask, request, jsonify
import git
from git import Repo
from werkzeug.utils import secure_filename
from os import path, mkdir

app = Flask(__name__)

# Create a directory to store the cloned repositories
REPO_DIR = 'cloned_repos'

# Create the directory if it doesn't exist
if not path.exists(REPO_DIR):
    mkdir(REPO_DIR)

# Function to clone a repository
def clone_repo(url):
    """Clone a git repository to a local directory."""
    repo_name = path.basename(path.basename(url))
    local_path = path.join(REPO_DIR, repo_name)
    try:
        Repo.clone_from(url, local_path)
    except git.exc.GitError as e:
        print(f"Error cloning repository: {e}")
        return False
    return True

# Flask route to clone a repository
@app.route('/clone', methods=['POST'])
def clone():
    """Clone a repository to a local directory."""
    url = request.json['url']
    if not url:
        return jsonify({'error': 'Repository URL is required'}), 400
    
    if not clone_repo(url):
        return jsonify({'error': 'Failed to clone repository'}), 500

    return jsonify({'message': 'Repository cloned successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
