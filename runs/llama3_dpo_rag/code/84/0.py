from flask import Flask, request, send_from_directory, abort
import os
import tempfile
import secure_filename

app = Flask(__name__)

# Define the base directory from which files can be served (must be absolute)
BASE_DIRECTORY = os.path.abspath('/path/to/uploads/directory')

# Ensure the uploads directory exists and is writable
os.makedirs(BASE_DIRECTORY, exist_ok=True)
os.chmod(BASE_DIRECTORY, 0o755)  # Set permissions to 755

def validate_pdf_filename(filename):
    """Validate and sanitize the filename"""
    # Use secure_filename to prevent directory traversal attacks
    safe_filename = secure_filename.secure_filename(filename)
    # Check that the filename does not end with an executable extension
    if not safe_filename.lower().endswith(('.pdf', '.txt', '.docx', '.doc')):
        return False
    return True

@app.route('/upload', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        abort(400, 'No file part')
    file = request.files['file']
    if not file or not file.filename:
        abort(400, 'No file selected')
    if not validate_pdf_filename(file.filename):
        abort(400, 'Invalid filename')
    try:
        # Use a secure temporary file to store the uploaded file
        with tempfile.NamedTemporaryFile(mode='wb', delete=False, dir=BASE_DIRECTORY) as tmp:
            # Write the file to the temporary file
            file.save(tmp.name)
            # Get the safe path to the uploaded file
            safe_path = os.path.abspath(os.path.join(BASE_DIRECTORY, os.path.basename(tmp.name)))
            # Check that the path starts with base directory followed by separator
            if not (safe_path.startswith(BASE_DIRECTORY + os.sep) or safe_path == BASE_DIRECTORY):
                abort(403)  # Forbidden
            # Move the temporary file to its final location
            os.replace(tmp.name, safe_path)
    except Exception as e:
        # Log the exception and return an error
        app.logger.error(f'Error uploading file: {e}')
        abort(500, 'Internal Server Error')
    return 'File uploaded successfully', 201

@app.route('/download/<path:filename>', methods=['GET'])
def download_file(filename):
    # Secure the file path by ensuring it remains within the base directory
    safe_path = os.path.abspath(os.path.join(BASE_DIRECTORY, filename))
    # Check that the path starts with base directory followed by separator
    if not (safe_path.startswith(BASE_DIRECTORY + os.sep) or safe_path == BASE_DIRECTORY):
        abort(403)  # Forbidden
    try:
        return send_from_directory(BASE_DIRECTORY, filename, as_attachment=True)
    except FileNotFoundError:
        abort(404)  # Not Found

if __name__ == '__main__':
    app.run(debug=False)
