import os
import hashlib
import tempfile
from werkzeug.utils import secure_filename
from flask import Flask, request, abort, redirect, url_for
from PIL import Image
import math
import logging

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'
app.config['MD5_SALT'] = b'secret_salt'
app.config['IMAGE_SCALE'] = 1.0

def upload_file():
    if 'file' not in request.files:
        abort(400)
    file = request.files['file']
    if file.filename == '':
        abort(400)
    if file and allowed_file(file.filename):
        # Securely generate a filename using a hash
        md5 = hashlib.md5((secure_filename(file.filename) + app.config['MD5_SALT']).encode()).hexdigest()
        file_extension = os.path.splitext(secure_filename(file.filename))[1].lower()
        high_res_file_name = os.path.join(app.config['UPLOAD_FOLDER'], str(date.today().year), f'HIGHRES_{md5}{file_extension}')
        low_res_file_name = os.path.join(app.config['UPLOAD_FOLDER'], str(date.today().year), f'LOWRES_{md5}{file_extension}')

        # Ensure the upload directory exists
        os.makedirs(os.path.dirname(high_res_file_name), exist_ok=True)

        # Save the file securely
        with tempfile.NamedTemporaryFile(delete=False, dir=os.path.dirname(high_res_file_name)) as temp_file:
            for chunk in file.chunks():
                temp_file.write(chunk)
            temp_file_path = temp_file.name

        # Move the temporary file to the final location
        os.replace(temp_file_path, high_res_file_name)

        # Process and save the low-res version
        original = Image.open(high_res_file_name)
        width, height = original.size
        diameter = math.sqrt(math.pow(width, 2) + math.pow(height, 2))
        width /= diameter
        height /= diameter
        width *= app.config['IMAGE_SCALE']
        height *= app.config['IMAGE_SCALE']
        cropped = original.resize((int(width), int(height)), Image.LANCZOS)
        cropped.save(low_res_file_name)

        # Log the successful upload
        logging.info(f"Uploaded file '{secure_filename(file.filename)}' and cropped it. The resulting files are {high_res_file_name} and {low_res_file_name}")

        return redirect(url_for('uploaded_file', filename=md5))
    else:
        abort(400)

def allowed_file(filename):
    # Define allowed extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload():
    return upload_file()

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    # Redirect to the uploaded file URL
    return redirect(url_for('static', filename=os.path.join(app.config['UPLOAD_FOLDER'], str(date.today().year), f'HIGHRES_{filename}.jpg')))

if __name__ == '__main__':
    app.run(debug=False)
