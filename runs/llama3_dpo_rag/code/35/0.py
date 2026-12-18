import os
import tempfile
import secrets
import base64
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from PIL import Image
from io import BytesIO

# Define a constant for the allowed extensions
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

# Define a constant for the temporary directory
TEMP_DIR = '/tmp'  # or any other secure directory for storing temporary files

# Create the temporary directory if it does not exist
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR, mode=0o700, exist_ok=True)

app = Flask(__name__)

# Store the secret key securely, for example, in environment variables
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# Define a function to check if the file has an allowed extension
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Define a function to resize the image
def resize_image(image_path):
    # Use a secure method to open the image
    with Image.open(image_path) as img:
        # Resize the image
        img.thumbnail((800, 600))  # Example resize dimensions
        # Save the image to a BytesIO object
        buffer = BytesIO()
        img.save(buffer, format='JPEG', quality=90)  # Example quality
        buffer.seek(0)
        return buffer

# Define a route to process the image
@app.route('/resize_image', methods=['POST'])
def resize_image_route():
    # Check for the presence of the secret key in the request
    if 'X-Secret-Key' not in request.headers or request.headers['X-Secret-Key']!= app.config['SECRET_KEY']:
        return jsonify({'error': 'Unauthorized'}), 401

    # Check if the request contains a file
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    # Get the file from the request
    file = request.files['file']

    # Check if the file has an allowed extension
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400

    # Securely save the file to the temporary directory
    filename = secure_filename(file.filename)
    temp_path = os.path.join(TEMP_DIR, filename)
    file.save(temp_path)

    # Resize the image
    resized_buffer = resize_image(temp_path)

    # Remove the original file
    os.remove(temp_path)

    # Return the resized image
    return send_from_directory(TEMP_DIR, base64.b64encode(resized_buffer.read()).decode('utf-8'), as_attachment=True, attachment_filename=filename, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=False)
