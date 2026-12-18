from flask import request, send_file, Flask
import os
import re
import json
from werkzeug.utils import secure_filename
from flask import abort

app = Flask(__name__)

@app.route('/download', methods=['POST'])
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    # Check if the request has the required file parameter
    if 'file' not in request.args:
        abort(400)  # Bad Request

    # Get the file name from the request
    filename = request.args.get('file', '')

    # Sanitize the filename to prevent directory traversal attacks
    filename = secure_filename(filename)

    # Check if the file exists
    file_path = os.path.join('/path/to/static/directory', filename)
    if not os.path.exists(file_path):
        abort(404)  # Not Found

    # Send the file as an attachment
    return send_file(file_path, as_attachment=True, attachment_filename=filename)

if __name__ == '__main__':
    app.run(debug=False)
