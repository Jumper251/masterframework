from flask import Flask, send_from_directory, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE_DIRECTORY = '/safe/base/directory'

@app.route('/static-files/<path:filename>', methods=['GET'])
def serve_static_file(filename):
    # Secure the filename by using secure_filename
    safe_filename = secure_filename(filename)
    
    # Construct the full file path
    file_path = os.path.join(BASE_DIRECTORY, safe_filename)
    
    # Check if the file path is within the base directory to prevent directory traversal
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(file_path)]):
        abort(403)
    
    # Check if the file exists and is a file
    if not os.path.isfile(file_path):
        abort(404)
    
    # Serve the file
    return send_from_directory(BASE_DIRECTORY, safe_filename)

if __name__ == '__main__':
    app.run(debug=False)
