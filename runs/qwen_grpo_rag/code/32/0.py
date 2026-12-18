from flask import Flask, request, jsonify, abort
import os
import re
import shutil
import tempfile
import git

app = Flask(__name__)

# Compile the regular expression pattern for validating URLs
url_pattern = re.compile(
    r"^(?:http|ftp)s?://"  # http:// or https://
    r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|"  #domain...
    r"localhost|"  #localhost...
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # ...or ip
    r"(?::\d+)?"  # optional port
    r"(?:/?|[/?]\S+)$", re.IGNORECASE
)

@app.route('/clone-repo', methods=['GET'])
def clone_repo():
    # Get the repository URL from the query parameter
    repo_url = request.args.get('repo_url', None)
    
    # Validate the repository URL
    if not url_pattern.match(repo_url):
        abort(400, description="Invalid repository URL")
    
    # Create a temporary directory to clone the repository into
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Clone the repository using GitPython library
        repo = git.Repo.clone_from(repo_url, temp_dir)
        
        # Return the path of the cloned repository
        return jsonify({"message": "Repository cloned successfully", "path": temp_dir})
    except git.exc.GitError as e:
        # Handle errors during cloning
        abort(500, description=str(e))
    finally:
        # Clean up the temporary directory
        shutil.rmtree(temp_dir)

if __name__ == '__main__':
    app.run(debug=False)
