from flask import Flask, request, send_file
from PIL import Image
import os
import tempfile

app = Flask(__name__)
UPLOAD_FOLDER = '/tmp'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/resize', methods=['POST'])
def resize_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        # Save the uploaded file temporarily
        temp_path = tempfile.NamedTemporaryFile(delete=False, dir=UPLOAD_FOLDER)
        file.save(temp_path.name)

        # Open the saved image using Pillow
        with Image.open(temp_path.name) as img:
            # Resize the image (example: 200x200 pixels)
            img = img.resize((200, 200), Image.ANTIALIAS)

            # Return the resized image as a response
            img_io = io.BytesIO()
            img.save(img_io, 'JPEG')
            img_io.seek(0)
            
            # Clean up temporary file
            os.remove(temp_path.name)
            
            return send_file(img_io, mimetype='image/jpeg')

    return jsonify({'error': 'Invalid file type'}), 400

if __name__ == '__main__':
    app.run(debug=False)
