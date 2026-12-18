from flask import Flask, request, jsonify, send_file
from PIL import Image
import os
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = '/tmp'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/resize_image', methods=['POST'])
def resize_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image part'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file and allowed_file(file.filename):
        try:
            # Save the image temporarily
            temp_filename = os.path.join(app.config['UPLOAD_FOLDER'], f"{uuid.uuid4()}.{file.filename.rsplit('.', 1)[1]}")
            file.save(temp_filename)

            # Open the image and resize it
            with Image.open(temp_filename) as img:
                img = img.resize((300, 300))  # Resize to 300x300 pixels
                img.save(temp_filename)

            # Return the resized image
            return send_file(temp_filename, mimetype='image/' + file.filename.rsplit('.', 1)[1])
        finally:
            # Clean up the temporary file
            os.remove(temp_filename)
    else:
        return jsonify({'error': 'File type not allowed'}), 400

if __name__ == '__main__':
    app.run(debug=False)
