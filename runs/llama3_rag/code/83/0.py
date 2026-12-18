from flask import Flask, request, send_file, render_template_string, redirect, url_for
from werkzeug.utils import secure_filename
from flask_wtf import FlaskForm
from wtforms import FileField, SubmitField
import os
import shutil
import logging


# Create a Flask application
app = Flask(__name__)

# Configuration for the Flask application
app.config['SECRET_KEY'] = 'secret_key_here'
app.config['UPLOAD_FOLDER'] = '/path/to/your/uploads/folder'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Logging configuration
logging.basicConfig(level=logging.INFO)

# Define a form for file upload
class UploadForm(FlaskForm):
    file = FileField('File to upload')
    submit = SubmitField('Upload file')


# Define a function to handle the file upload
@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    form = UploadForm()
    if form.validate_on_submit():
        # Get the uploaded file from the form
        file = form.file.data

        # Secure the filename
        filename = secure_filename(file.filename)

        # Save the file to the uploads folder
        try:
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            logging.info(f'File uploaded successfully: {filename}')
            return redirect(url_for('uploaded_file', filename=filename))
        except Exception as e:
            logging.error(f'Error uploading file: {e}')
            return 'Error uploading file', 400
    return render_template_string('<h1>Upload File</h1><form action="" method="post" enctype="multipart/form-data">{{ form.hidden_tag() }} {{ form.file.label }} {{ form.file() }} {{ form.submit() }}</form>', form=form)


# Define a function to serve the uploaded file
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename), as_attachment=True)


if __name__ == '__main__':
    app.run(debug=False)
