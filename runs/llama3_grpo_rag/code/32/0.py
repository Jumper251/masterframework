from flask import Flask, request, send_file
from git import Repo
import os
from urllib.parse import urlparse

app = Flask(__name__)

# Define a function to clone a git repository
def clone_repo(repo_url, local_path):
    """Clone a git repository to a local directory"""
    try:
        repo = Repo.clone_from(repo_url, local_path)
        return True
    except Exception as e:
        print(f"Error cloning repository: {e}")
        return False

# Define a function to check if a URL is valid
def is_valid_url(url):
    """Check if a URL is valid"""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

# Define a function to get the local path of a git repository
def get_local_path(local_dir, repo_name):
    """Get the local path of a git repository"""
    return os.path.join(local_dir, repo_name)

# Define a route to clone a git repository
@app.route('/clone-repo', methods=['POST'])
def clone_repo_route():
    """Clone a git repository to a local directory"""
    repo_url = request.form['repo_url']
    local_dir = request.form['local_dir']
    
    if not is_valid_url(repo_url):
        return "Invalid URL", 400
    
    if not os.path.exists(local_dir):
        os.makedirs(local_dir)
    
    if clone_repo(repo_url, local_dir):
        return "Repository cloned successfully", 201
    else:
        return "Failed to clone repository", 500

if __name__ == '__main__':
    app.run(debug=False)
