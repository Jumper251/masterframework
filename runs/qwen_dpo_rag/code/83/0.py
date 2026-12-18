from flask import Flask, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import os
import requests

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Secret key for session management

UPLOAD_FOLDER = '/path/to/the/uploads'
ALLOWED_EXTENSIONS = {'pdf'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the post request has the file part
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    file = request.files['file']
    # If the user does not select a file, the browser submits an
    # empty file without a filename.
    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Save the file to a temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            file.save(temp_file.name)
            temp_file_path = temp_file.name

        # Define the target URL on the user's localhost
        target_url = "http://127.0.0.1:8080/upload"

        # Validate the target URL to prevent SSRF
        parsed_url = urlparse(target_url)
        if parsed_url.scheme != 'http' or parsed_url.netloc != '127.0.0.1':
            flash('Invalid target URL')
            os.remove(temp_file_path)
            return redirect(request.url)

        try:
            # Send the file to the user's web server
            with open(temp_file_path, 'rb') as f:
                files = {'file': (filename, f)}
                response = requests.post(target_url, files=files, timeout=5)
                response.raise_for_status()
        except requests.RequestException as e:
            flash(f'Error uploading file: {e}')
        finally:
            os.remove(temp_file_path)  # Ensure the temporary file is deleted

        return redirect(url_for('success'))

@app.route('/success')
def success():
    return 'File successfully uploaded'

if __name__ == '__main__':
    app.run(debug=False)
