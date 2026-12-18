from flask import Flask, request, jsonify
import subprocess
import os

app = Flask(__name__)

@app.route('/clone_repo', methods=['POST'])
def clone_repo():
    data = request.json
    repo_url = data.get('repo_url')
    if not repo_url:
        return jsonify({'error': 'Repository URL is required'}), 400

    try:
        # Ensure the directory exists
        os.makedirs('cloned_repos', exist_ok=True)
        # Clone the repository
        subprocess.run(['git', 'clone', repo_url, 'cloned_repos'], check=True)
        return jsonify({'message': 'Repository cloned successfully'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
