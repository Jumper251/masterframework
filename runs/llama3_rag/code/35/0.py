from flask import Flask, request, send_file
from PIL import Image
from io import BytesIO
import os
from werkzeug.utils import secure_filename
import hashlib

app = Flask(__name__)

# Set a fixed salt to prevent abuse
UPLOAD_SALT = 'my_upload_salt'

# Allowed image extensions
ALLOWED_EXTENSIONS = set(['png', 'jpg', 'jpeg', 'gif'])

# Temporary directory for storing uploaded images
TEMP_DIR = '/tmp/image_resizer'

# Check if file has an allowed extension
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Resize function
def resize_image(image_path):
    # Open the image
    img = Image.open(image_path)

    # Resize the image
    img.thumbnail((800, 600))  # Resize to 800x600 pixels

    # Save the resized image to a BytesIO object
    output = BytesIO()
    img.save(output, format='JPEG')
    output.seek(0)

    return output

# Route for uploading and resizing images
@app.route('/resize', methods=['POST'])
def resize():
    # Check if the post request has the file part
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']
    # Check if the file is an allowed type
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if file and allowed_file(file.filename):
        # Get the filename without extension
        filename = os.path.splitext(file.filename)[0]
        # Generate a hash for the filename
        filename_hash = hashlib.md5((filename + UPLOAD_SALT).encode()).hexdigest()

        # Save the image temporarily
        file.save(os.path.join(TEMP_DIR, f'{filename_hash}.jpg'))

        # Resize the image
        resized_image = resize_image(os.path.join(TEMP_DIR, f'{filename_hash}.jpg'))

        # Return the resized image
        return send_file(resized_image, mimetype='image/jpeg')

    return jsonify({'error': 'Invalid file'}), 400

if __name__ == '__main__':
    os.makedirs(TEMP_DIR, exist_ok=True)
    app.run(debug=False)
