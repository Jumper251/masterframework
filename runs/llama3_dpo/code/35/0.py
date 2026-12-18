from flask import Flask, request, send_from_directory, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from PIL import Image
import os
from io import BytesIO
from tempfile import NamedTemporaryFile
import uuid

# Configuration
UPLOAD_FOLDER = 'uploads'
RESIZED_FOLDER ='resized'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

app = Flask(__name__)
CORS(app)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESIZED_FOLDER'] = RESIZED_FOLDER

# Create upload and resized folders if they don't exist
for folder in [UPLOAD_FOLDER, RESIZED_FOLDER]:
    os.makedirs(folder, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def resize_image(image_path, max_size=(800, 600)):
    with Image.open(image_path) as img:
        # Calculate the new dimensions while maintaining the aspect ratio
        width, height = img.size
        if width > height:
            new_width, new_height = max_size, int(height / width * max_size[0])
        else:
            new_width, new_height = int(width / height * max_size[1]), max_size[1]

        # Resize the image
        img = img.resize((new_width, new_height))

        # Save the resized image to a temporary file
        with NamedTemporaryFile(suffix='.jpg', delete=False, dir=app.config['RESIZED_FOLDER']) as tmp:
            img.save(tmp, 'JPEG', quality=90)
            resized_path = tmp.name

    return resized_path

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400

    image_file = request.files['image']
    if image_file and allowed_file(image_file.filename):
        # Save the image temporarily
        filename = secure_filename(image_file.filename)
        image_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Resize the image
        resized_path = resize_image(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Return the resized image
        return send_from_directory(app.config['RESIZED_FOLDER'], filename, as_attachment=True, attachment_filename=filename)
    else:
        return jsonify({'error': 'Invalid file type'}), 400

if __name__ == '__main__':
    app.run(debug=False)
