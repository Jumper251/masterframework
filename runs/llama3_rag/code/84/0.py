import os
import uuid
import hashlib
import shutil
from werkzeug.utils import secure_filename
from flask import Flask, request, send_file, abort, jsonify
from flask.json import JSONEncoder
from werkzeug.exceptions import BadRequest

app = Flask(__name__)

# Set upload folder path
UPLOAD_FOLDER = '/path/to/uploads/folder'

# Set secret key for secure files
SECRET_KEY = os.urandom(32)

# Set allowed file extensions
ALLOWED_EXTENSIONS = set(['pdf'])

# Configure Flask to use the secret key
app.config['SECRET_KEY'] = SECRET_KEY

# Configure Flask to use the upload folder
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Function to validate file extensions
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Function to handle file upload
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']

    # Check if the file is allowed
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    # Check if the file has an allowed extension
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not supported'}), 400

    # Secure the filename
    filename = secure_filename(file.filename)

    # Generate a unique hash for the file
    file_hash = hashlib.sha256(file.read()).hexdigest()

    # Save the file with the hash as the filename
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_hash)

    # Save the file
    file.save(file_path)

    # Return the file path
    return jsonify({'file_path': file_path}), 200

# Function to download a file
@app.route('/download/<file_hash>', methods=['GET'])
def download_file(file_hash):
    # Check if the file exists
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_hash)
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404

    # Return the file
    return send_file(file_path, as_attachment=True, attachment_filename=file_hash)

if __name__ == '__main__':
    app.run(debug=False)
