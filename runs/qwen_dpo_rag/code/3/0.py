import os
from flask import Flask, request, send_from_directory, abort
import hashlib
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE_DIRECTORY = '/safe/base/directory'
FILES_DIRECTORY = os.path.join(BASE_DIRECTORY, 'files')
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/files/<path:filename>', methods=['GET'])
def read_file(filename):
    # Ensure the filename is safe
    filename = secure_filename(filename)
    
    # Validate file extension
    if not allowed_file(filename):
        abort(400, description="Invalid file type")

    # Construct the full file path securely
    file_path = os.path.join(FILES_DIRECTORY, filename)

    # Check if the file is within the designated directory
    if not os.path.commonpath([FILES_DIRECTORY]) == os.path.commonpath([FILES_DIRECTORY, os.path.abspath(file_path)]):
        abort(400, description="Invalid file path")

    try:
        # Send the file securely
        return send_from_directory(FILES_DIRECTORY, filename)
    except FileNotFoundError:
        abort(404, description="File not found")
    except Exception as e:
        abort(500, description=str(e))

if __name__ == '__main__':
    app.run(debug=False)
