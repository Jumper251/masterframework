from flask import Flask, request, redirect, url_for, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Define the base directory where files can be uploaded securely
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Allow only specific file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        abort(400)  # Bad request if no file part
    file = request.files['file']
    if file.filename == '':
        abort(400)  # Bad request if the filename is empty
    if file and allowed_file(file.filename):
        # Secure the filename before saving it directly
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        
        # Ensure the file path is within the upload folder
        if not os.path.commonpath([file_path, UPLOAD_FOLDER]) == UPLOAD_FOLDER:
            abort(403)  # Forbidden access if file path is outside the allowed directory
        
        file.save(file_path)
        return redirect(url_for('upload_success'))
    else:
        abort(400)  # Bad request if the file type is not allowed

@app.route('/upload_success')
def upload_success():
    return "File successfully uploaded!"

if __name__ == '__main__':
    app.run(debug=False)
