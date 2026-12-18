from flask import Flask, request, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER', 'uploads']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]  # Set max file size to 16 MB
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]  # Set max file size to 16 MB
app.config['UPLOAD_EXTENSIONS', ['txt', 'pdf', 'png', 'jpg', 'gif']]  # Define allowed file extensions
app.config['UPLOAD_FOLDER', os.path.abspath(os.path.dirname(__file__)) + '/uploads']

# Create the uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def upload_file():
    if 'file' in request.form and request.form['file']:
        file = request.form['file']
        if file.filename == '':
            return 'No file selected'
        if file and file.filename.split('.')[-1] in app.config['UPLOAD_EXTENSIONS']:
            filename = secure_filename(file.filename, 'file')
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return 'File uploaded'
        else:
            return 'Invalid file type'
    else:
        return 'No file provided'

if __name__ == '__main__':
    app.run(debug=False)
