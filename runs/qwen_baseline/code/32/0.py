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
        # Define the directory where the repo will be cloned
        repo_dir = os.path.join(os.getcwd(), 'cloned_repos', os.path.basename(repo_url).replace('.git', ''))
        
        # Clone the repository
        subprocess.run(['git', 'clone', repo_url, repo_dir], check=True)
        
        return jsonify({'message': f'Repository cloned successfully to {repo_dir}'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Failed to clone repository: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
