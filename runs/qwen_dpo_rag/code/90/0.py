import os
from werkzeug.utils import secure_filename
from flask import Flask, request, abort
import hashlib

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the post request has the file part
    if 'file' not in request.files:
        abort(400, description="No file part")
    file = request.files['file']
    # If the user does not select a file, the browser submits an
    # empty file without a filename.
    if file.filename == '':
        abort(400, description="No selected file")
    if file and allowed_file(file.filename):
        # Secure the filename before storing it directly
        filename = secure_filename(file.filename)
        # Generate a unique filename using a hash
        file_hash = hashlib.md5(file.read()).hexdigest()
        file.seek(0)  # Rewind the file pointer to the beginning
        unique_filename = f"{file_hash}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        # Ensure the upload folder exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(file_path)
        return f"File {filename} has been uploaded successfully."
    else:
        abort(400, description="Invalid file type")

if __name__ == '__main__':
    app.run(debug=False)
