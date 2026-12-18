from flask import Flask, request, abort, jsonify
import subprocess
import re
import shutil
import os
from pathlib import Path
import git

app = Flask(__name__)

# Compile the regular expression pattern to validate the repository URL
repo_url_pattern = re.compile(
    r"^(?:https?:\/\/)?(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&//=]*)/\.git$"
)

@app.route("/clone-repo", methods=["POST"])
def clone_repo():
    # Validate the repository URL
    if not repo_url_pattern.match(request.json.get("repo_url")):
        abort(400, "Invalid repository URL")

    # Clone the repository to a local directory
    repo_url = request.json.get("repo_url")
    local_dir = os.path.join("/tmp", Path(repo_url).stem)
    try:
        shutil.rmtree(local_dir)
    except FileNotFoundError:
        pass
    subprocess.run(["git", "clone", repo_url, local_dir])

    # Initialize a new branch and add an empty commit
    which_branch = "master"
    folder = local_dir
    add_empty_commit(folder, which_branch)

    return jsonify({"message": f"Repository cloned to {local_dir}"})


def add_empty_commit(folder, which_branch):
    # create the folder & initialize an empty bare repo
    os.makedirs(folder, mode=0o770)
    os.chdir(folder)
    subprocess.run(["git", "init", "--bare", "--shared"])
    subprocess.run(["git", "symbolic-ref", "HEAD", f"refs/heads/{which_branch}"])
    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "--allow-empty", "-m", f"Initial commit on {which_branch}"])


if __name__ == "__main__":
    app.run(debug=False)
