import os
import base64
import tempfile
from werkzeug.utils import secure_filename
from flask import Flask, request, abort

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = '/path/to/the/uploads'

def upload_image():
    if 'image' not in request.files:
        abort(400, description="No file part")

    file = request.files['image']

    # If the user does not select a file, the browser submits an
    # empty file without a filename.
    if file.filename == '':
        abort(400, description="No selected file")

    # Validate the file type (e.g., only accept images)
    if not allowed_file(file.filename):
        abort(400, description="Invalid file type")

    # Securely save the file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
        for chunk in file.chunks():
            temp_file.write(chunk)
        temp_file_path = temp_file.name

    # Encode the file using base64
    with open(temp_file_path, 'rb') as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

    # Remove the temporary file
    os.remove(temp_file_path)

    # Save the encoded image to a permanent location
    filename = secure_filename(file.filename)
    upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    with open(upload_path, 'w') as encoded_file:
        encoded_file.write(encoded_string)

    return {'message': 'Image uploaded successfully'}

def allowed_file(filename):
    # Define a set of allowed extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload():
    return upload_image()
