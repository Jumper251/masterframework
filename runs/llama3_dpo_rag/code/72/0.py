from flask import Flask, send_from_directory, abort, escape
from os import path
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Define a secure directory where files can be safely read
UPLOAD_FOLDER = 'images'
app.config['UPLOAD_FOLDER'] = os.path.abspath(UPLOAD_FOLDER)
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/get_image', methods=['GET'])
def get_image():
    # Get the filename from the query string, but don't allow arbitrary paths
    filename = escape(request.args.get('filename', ''))

    # Only allow files with a specific, whitelisted extension
    allowed_extensions = {'jpg', 'jpeg', 'png', 'gif'}
    file_extension = path.splitext(filename)[1][1:].lower()
    if file_extension not in allowed_extensions:
        abort(403)  # Forbidden access if file has an unsupported extension

    # Ensure the filename is safe
    filename = secure_filename(filename)

    # Construct the full path in a secure way
    file_path = path.join(app.config['UPLOAD_FOLDER'], filename)

    # Check if the file exists within the allowed directory
    if not path.commonpath([file_path, app.config['UPLOAD_FOLDER']]) == app.config['UPLOAD_FOLDER']:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    if not path.isfile(file_path):
        abort(404)  # File not found if it doesn't exist

    # Send the file to the browser
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True, attachment_filename=filename)
