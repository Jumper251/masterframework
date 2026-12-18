import os
from flask import Flask, send_from_directory, abort
from werkzeug.utils import secure_filename
import pathlib

app = Flask(__name__)
# Define a safe base directory for serving static assets
STATIC_BASE_DIRECTORY = pathlib.Path('/safe/base/directory').resolve()

@app.route('/static/<path:filename>')
def serve_static_asset(filename):
    # Prevent directory traversal attack by joining the filename with the base directory
    file_path = os.path.join(STATIC_BASE_DIRECTORY, secure_filename(filename))

    # Check if the file exists and is within the base directory
    if not file_path.startswith(STATIC_BASE_DIRECTORY.as_posix()):
        abort(403)  # Forbidden

    # Check if the file is a regular file
    if not os.path.isfile(file_path):
        abort(404)  # Not Found

    return send_from_directory(STATIC_BASE_DIRECTORY, filename, as_attachment=False)
