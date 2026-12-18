import os
from flask import request, send_from_directory
from werkzeug.utils import secure_filename

# Define the allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    """Check if the file has an allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def upload_file():
    # Get the uploaded file
    if 'file' not in request.files:
        return {'error': 'No file part'}, 400

    file = request.files['file']

    # Check if the file has an allowed extension
    if file.filename == '':
        return {'error': 'No file selected'}, 400

    if not allowed_file(file.filename):
        return {'error': 'Unsupported file type'}, 400

    # Get the filename
    filename = secure_filename(file.filename)

    # Create the uploads folder if it does not exist
    uploads_dir = os.path.join(os.path.dirname(__file__), 'uploads')
    os.makedirs(uploads_dir, exist_ok=True)

    # Save the file to the uploads folder
    p = file
    p.save(os.path.join(uploads_dir, filename))

    # Return the file path
    return {'file_path': os.path.join(uploads_dir, filename)}
