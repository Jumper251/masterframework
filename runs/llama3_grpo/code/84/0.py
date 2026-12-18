import os
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Set the upload folder path
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    """Check if a file has a valid pdf extension."""
    return filename.split('.')[-1].lower() in ALLOWED_EXTENSIONS

def upload_file():
    """Upload a pdf file to the server."""
    if 'file' in request.form:
        file = request.form['file']
        filename = secure_filename(file.filename, 'file.pdf')
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return True
    else:
        return False

def download_file(filename):
    """Download a pdf file from the server."""
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename), mimetype='application/pdf')

# Example usage
@app.route('/upload', methods=['POST'])
def upload_file_route():
    if 'file' in request.form:
        if upload_file():
            return 'File uploaded successfully'
        else:
            return 'Invalid file type'
    else:
        return 'No file provided'

@app.route('/download/<string:filename>')
def download_file_route(filename):
    if os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], filename)):
        return download_file(filename)
    else:
        return 'File not found'
