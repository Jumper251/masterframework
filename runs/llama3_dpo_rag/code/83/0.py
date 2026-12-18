import os
from flask import Flask, request, send_file, abort, safe_join
from werkzeug.utils import secure_filename
import tempfile
import shutil

# Define allowed file extensions for uploads
ALLOWED_EXTENSIONS = {'pdf'}

# Define a safe directory for uploads
UPLOAD_FOLDER = 'uploads'

# Create the upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = safe_join(app.root_path, UPLOAD_FOLDER)

def allowed_file(filename):
    """Check if the file has a valid extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    # Get the file from the request
    if 'file' not in request.files:
        abort(400, 'No file part')

    file = request.files['file']

    # Check if the file has a valid extension
    if not allowed_file(file.filename):
        abort(400, 'Invalid file type')

    # Securely store the file
    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    # Return a success response
    return 'File uploaded successfully', 201
