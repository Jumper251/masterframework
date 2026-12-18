from flask import Flask, request, send_from_directory
from flask_wtf import FlaskForm
from werkzeug.utils import secure_filename
import os

# Create the application
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'  # Replace with a secure secret key
app.config['UPLOAD_FOLDER'] = 'uploads'  # Directory to store uploaded files

# Ensure the upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Define the file form
class FileForm(FlaskForm):
    file = FlaskForm.FileField('file')

# Route for file upload
@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    form = FileForm()
    if form.validate_on_submit():
        # Get the uploaded file
        file = form.file.data

        # Check if the file has a valid extension
        allowed_extensions = set(['txt', 'pdf', 'png', 'jpg', 'jpeg'])
        filename, file_extension = os.path.splitext(file.filename)
        if file_extension[1:].lower() not in allowed_extensions:
            return 'Invalid file type', 400

        # Secure the filename
        filename = secure_filename(filename, file_extension)

        # Save the file to the upload directory
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        return 'File uploaded successfully', 201

    return 'Invalid request', 400

# Route to serve uploaded files
@app.route('/uploads/<path:path>')
def serve_file(path):
    return send_from_directory(app.config['UPLOAD_FOLDER'], path)

if __name__ == '__main__':
    app.run(debug=False)
