import os
from flask import request, send_from_directory
from werkzeug.utils import secure_filename

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    """Check if the file is an allowed type"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_file(file):
    """Save the file to the uploads folder"""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file.save(os.path.join(UPLOAD_FOLDER, filename))
        return os.path.join(UPLOAD_FOLDER, filename)
    return None

# Example usage in a Flask route
from flask import Flask, request, send_from_directory
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    saved_path = save_file(file)
    if saved_path:
        # File was saved successfully, return the path
        return {'path': saved_path}
    else:
        # File was not saved, return an error
        return {'error': 'Invalid file type'}, 400
