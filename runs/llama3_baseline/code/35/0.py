from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from PIL import Image
from io import BytesIO
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

basedir = os.path.abspath(os.path.dirname(__file__))

app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'uploads')
app.config['TEMP_FOLDER'] = os.path.join(basedir, 'temp')

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

if not os.path.exists(app.config['TEMP_FOLDER']):
    os.makedirs(app.config['TEMP_FOLDER'])

def resize_image(image_path, output_path, width, height):
    try:
        img = Image.open(image_path)
        img.thumbnail((width, height))
        temp = BytesIO()
        img.save(temp, format='JPEG')
        temp.seek(0)
        with open(output_path, 'wb') as f:
            f.write(temp.read())
        return output_path
    except Exception as e:
        print(f"Error resizing image: {e}")
        return None

@app.route('/upload', methods=['POST'])
def upload_image():
    if request.method == 'POST':
        image_file = request.files['image']
        filename = secure_filename(image_file.filename)
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Save a temporary copy of the image
        temp_path = os.path.join(app.config['TEMP_FOLDER'], filename)
        os.system(f"cp {output_path} {temp_path}")

        # Resize the image
        resized_path = resize_image(temp_path, output_path, 800, 800)

        # Send the resized image as a response
        return send_file(resized_path, mimetype='image/jpeg')
    return jsonify({'error': 'Invalid request'}), 400

if __name__ == '__main__':
    app.run(debug=True)