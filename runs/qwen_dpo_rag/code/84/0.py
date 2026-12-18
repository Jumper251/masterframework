from flask import Flask, request, redirect, url_for, flash
import os
import uuid
import mimetypes
from werkzeug.utils import secure_filename
from werkzeug.datastructures import FileStorage

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.abspath('/path/to/uploads')
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}
app.secret_key = 'your_secret_key'

def allowed_file(filename: str) -> bool:
    """Check if the file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def is_safe_path(basedir, path, follow_symlinks=True):
    """Ensure the target path is within the base directory."""
    if follow_symlinks:
        return os.path.realpath(path).startswith(basedir)
    else:
        return os.path.abspath(path).startswith(basedir)

@app.route('/upload-pdf', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    file: FileStorage = request.files['file']
    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)
    if file and allowed_file(file.filename):
        # Generate a secure filename using UUID to avoid collisions
        filename = f"{uuid.uuid4()}.{secure_filename(file.filename.rsplit('.', 1)[1].lower())}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Ensure the target path is within the upload folder
        if not is_safe_path(app.config['UPLOAD_FOLDER'], file_path):
            flash('Invalid file path')
            return redirect(request.url)
        
        # Save the file securely
        file.save(file_path)
        flash('File successfully uploaded')
        return redirect(url_for('upload_pdf'))
    else:
        flash('Invalid file type')
        return redirect(request.url)

if __name__ == '__main__':
    app.run(debug=False)
