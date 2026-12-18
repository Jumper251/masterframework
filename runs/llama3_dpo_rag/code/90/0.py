import os
from flask import Flask, request, abort, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Define a secure directory where files can be safely uploaded
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Define allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

# Ensure the upload folder is within the current working directory
# and does not allow traversal
safe_upload_folder = os.path.abspath(os.path.join(os.getcwd(), 'uploads'))

def allowed_file(filename):
    """Check if the file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    # Ensure the request is a multipart/form-data request
    if 'file' not in request.files:
        abort(400)  # Bad request

    file = request.files['file']
    
    # Check if the file has a valid name and an allowed extension
    if not file or not allowed_file(file.filename):
        abort(400)  # Bad request

    # Use secure_filename to prevent path traversal
    filename = secure_filename(file.filename)

    # Construct the full path in a secure way
    file_path = os.path.join(safe_upload_folder, filename)

    # Check if the file already exists, to avoid overwriting
    if os.path.exists(file_path):
        abort(409)  # Conflict, file already exists

    # Save the file to the safe upload directory
    try:
        file.save(os.path.join(safe_upload_folder, filename))
    except OSError:
        abort(500)  # Internal server error

    return send_from_directory(safe_upload_folder, filename, as_attachment=True)
