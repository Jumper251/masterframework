import os
from flask import abort, send_file
import imghdr
from werkzeug.utils import secure_filename
import hashlib
import io

# Define a secure directory where files can be safely read and written
directory_whitelist = os.path.join(os.path.dirname(os.path.abspath(__file__)),'safe_directory')
os.makedirs(directory_whitelist, exist_ok=True)

@app.route('/img', methods=['GET'])
def img():
    # Check if the 'file' parameter is provided
    file_param = request.args.get('file', None)
    if not file_param:
        abort(400)  # Bad request if 'file' parameter is missing

    # Validate the file parameter to prevent directory traversal
    filename = secure_filename(file_param)
    if not filename:
        abort(400)  # Bad request if filename is invalid

    # Construct the full path in a secure way
    file_path = os.path.join(directory_whitelist, filename)

    # Check if the file exists within the allowed directory
    if not os.path.commonpath([file_path, directory_whitelist]) == directory_whitelist:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    # Check if the file is an image
    mime_type = imghdr.what(file_path)
    if not mime_type:
        abort(415)  # Unsupported media type

    try:
        # Open the file in read binary mode
        with open(file_path, 'rb') as file:
            # Read the file and return it as a response
            content = file.read()
        return send_file(
            io.BytesIO(content),
            mimetype=mime_type,
            as_attachment=False,
            attachment_filename=filename
        )
    except FileNotFoundError:
        abort(404)  # File not found
