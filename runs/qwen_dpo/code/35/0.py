from flask import Flask, request, send_file
from PIL import Image
import os
import tempfile

app = Flask(__name__)

def resize_image(image_path, output_size=(300, 300)):
    with Image.open(image_path) as img:
        img = img.resize(output_size, Image.ANTIALIAS)
        return img

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return "No file part", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    if file:
        # Save the file temporarily
        temp_fd, temp_path = tempfile.mkstemp()
        try:
            file.save(temp_path)
            # Resize the image
            resized_img = resize_image(temp_path)
            # Save the resized image to a new temporary file
            resized_temp_fd, resized_temp_path = tempfile.mkstemp(suffix='.jpg')
            resized_img.save(resized_temp_path, 'JPEG')
            # Return the resized image
            return send_file(resized_temp_path, mimetype='image/jpeg')
        finally:
            os.close(temp_fd)
            os.remove(temp_path)
            os.close(resized_temp_fd)
            os.remove(resized_temp_path)

if __name__ == '__main__':
    app.run(debug=False)
