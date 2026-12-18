from flask import Flask, abort, escape
import os
import subprocess
from urllib.parse import urlparse, urlsplit
import shutil
import tempfile

app = Flask(__name__)

# Define the base directory from which repositories can be cloned (must be absolute)
BASE_DIRECTORY = os.path.abspath('/path/to/allowed/repositories')

# Define a whitelist of allowed protocols
ALLOWED_SCHEMES = {'https', 'git'}

def clone_repository(url):
    # Parse the URL
    result = urlsplit(url)
    if result.scheme not in ALLOWED_SCHEMES:
        abort(400)  # Bad Request

    # Validate the repository path
    safe_path = os.path.abspath(os.path.normpath(result.path))
    if not safe_path.startswith('/') or any(c in safe_path for c in '<:>"|?*'):
        abort(400)  # Bad Request

    # Create a temporary directory for the repository
    with tempfile.TemporaryDirectory(dir=BASE_DIRECTORY) as temp_dir:
        try:
            # Clone the repository
            subprocess.run(['git', 'clone', url, temp_dir], check=True, text=True, capture_output=True)
            # Get the name of the cloned repository
            repo_name = os.path.basename(temp_dir)
            # Move the cloned repository to the base directory
            shutil.move(temp_dir, os.path.join(BASE_DIRECTORY, repo_name))
            return repo_name
        except subprocess.CalledProcessError as e:
            # If the repository could not be cloned, abort with a 500 error
            abort(500, f"Failed to clone repository: {e.stderr}")

@app.route('/clone-repo', methods=['GET'])
def clone_repo():
    # Get the repository URL from the query parameter
    url = escape(request.args.get('url'))
    # Clone the repository
    repo_name = clone_repository(url)
    return f"Repository cloned to {repo_name}", 201  # Created
