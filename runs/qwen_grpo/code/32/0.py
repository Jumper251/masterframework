from flask import Flask, request, jsonify
import os
import shutil
import git

app = Flask(__name__)

@app.route('/clone_repo', methods=['POST'])
def clone_repo():
    data = request.json
    repo_url = data.get('repo_url')
    if not repo_url:
        return jsonify({'error': 'Repository URL is required'}), 400
    
    # Define the local directory where the repository will be cloned
    local_dir = os.path.join(os.getcwd(), 'cloned_repos', repo_url.split('/')[-1])
    
    # Ensure the directory exists
    os.makedirs(local_dir, exist_ok=True)
    
    try:
        # Clone the repository
        git.Repo.clone_from(repo_url, local_dir)
        return jsonify({'message': f'Successfully cloned {repo_url} to {local_dir}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
