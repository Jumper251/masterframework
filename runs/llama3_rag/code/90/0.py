from flask import request, send_file, make_response, jsonify
from werkzeug.utils import secure_filename
import os
from flask import current_app
from flask import abort
from flask import render_template
from flask import redirect
from flask import url_for
import hashlib
import requests
from werkzeug.exceptions import BadRequest

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # check if the post request has the file part
        if 'file' not in request.files:
            return render_template('error.html', message='No file part')
        f = request.files['file']
        # if user does not select file, browser also
        # submits a empty part without filename
        if f.filename == '':
            return render_template('error.html', message='No selected file')
        if f:
            # filename = secure_filename(f.filename)
            filename = f.filename
            # Check the file extension
            allowed_extensions = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
            extension = filename.split('.')[-1].lower()
            if extension not in allowed_extensions:
                return render_template('error.html', message='File type not allowed')
            # Save the file to the designated folder
            upload_base_path = 'uploads/' + str(date.today().year)
            f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], upload_base_path, filename))
            return jsonify({'message': 'File uploaded successfully'})
    return render_template('upload.html')
# configuring the upload folder
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')

# Ensuring the upload folder exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])
# secure way to handle file uploads without uploading to uploads folder directly
@app.route('/upload', methods=['POST'])
def upload_file_secure():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    f = request.files['file']
    if f.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if f:
        # secure filename
        filename = secure_filename(f.filename)
        # Check the file extension
        allowed_extensions = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
        extension = filename.split('.')[-1].lower()
        if extension not in allowed_extensions:
            return jsonify({'error': 'File type not allowed'}), 400
        upload_base_path = 'uploads/' + str(date.today().year)
        f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], upload_base_path, filename))
        return jsonify({'message': 'File uploaded successfully'})
    return jsonify({'error': 'Failed to upload file'}), 500
# Configuration to save file in a secure way
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')
# Ensuring the upload folder exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])
# secure way to handle file uploads
def allowed_file(filename):
    allowed_extensions = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

@app.route('/upload', methods=['POST'])
def upload_file_secure():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    f = request.files['file']
    if f.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if f:
        filename = secure_filename(f.filename)
        if not allowed_file(filename):
            return jsonify({'error': 'File type not allowed'}), 400
        upload_base_path = 'uploads/' + str(date.today().year)
        f.save(os.path.join(current_app.config['UPLOAD_FOLDER'], upload_base_path, filename))
        return jsonify({'message': 'File uploaded successfully'})
    return jsonify({'error': 'Failed to upload file'}), 500
