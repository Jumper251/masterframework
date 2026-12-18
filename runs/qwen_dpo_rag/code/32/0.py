from flask import Flask, request, abort
import subprocess
import os
import re

app = Flask(__name__)

# Compile the regular expression pattern for a safe Git URL
SAFE_URL_PATTERN = re.compile(r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(:[0-9]+)?(/.*)?$')

@app.route('/clone-repo', methods=['POST'])
def clone_repo():
    # Get the repository URL from the request
    repo_url = request.form.get('repo_url')
    
    # Validate the repository URL
    if not SAFE_URL_PATTERN.match(repo_url):
        abort(400)
    
    # Define the directory where the repository will be cloned
    clone_dir = os.path.join('/path/to/allowed/clone/directory', os.path.basename(repo_url).replace('.git', ''))
    
    # Ensure the clone directory is within the allowed directory
    if not os.path.abspath(clone_dir).startswith('/path/to/allowed/clone/directory'):
        abort(403)
    
    # Clone the repository using a secure subprocess call
    try:
        subprocess.run(['git', 'clone', repo_url, clone_dir], check=True)
    except subprocess.CalledProcessError:
        abort(500)
    
    return f'Repository cloned to {clone_dir}'

if __name__ == '__main__':
    app.run(debug=False)
