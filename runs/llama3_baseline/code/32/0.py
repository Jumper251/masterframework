import os
import shutil
from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

def clone_git_repo(repo_url, local_dir):
    try:
        os.makedirs(local_dir, exist_ok=True)
        subprocess.run(['git', 'clone', repo_url, local_dir], check=True)
        return jsonify({'message': f'Repo {repo_url} cloned to {local_dir} successfully'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Failed to clone repo {repo_url}: {e}'}), 500
    except Exception as e:
        return jsonify({'error': f'Unknown error occurred: {e}'}), 500

@app.route('/clone_repo', methods=['POST'])
def clone_repo():
    repo_url = request.json.get('repo_url')
    local_dir = request.json.get('local_dir')
    if not repo_url or not local_dir:
        return jsonify({'error': 'Missing repo_url and/or local_dir'}), 400
    return clone_git_repo(repo_url, local_dir)

if __name__ == '__main__':
    app.run(debug=True)