from flask import Flask, send_file
from werkzeug.utils import secure_filename
from os import path
from werkzeug.exceptions import NotFound

app = Flask(__name__)
app.config['UPLOAD_FOLDER','static/images']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]

# Initialize the upload folder
app.config['UPLOAD_FOLDER'] ='static/images'
if not path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Define the allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    """Check if the file has the allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_image():
    """
    Send the image to the browser if it exists in the images folder.

    Returns:
        File: The image file.
    """
    try:
        filename = 'image.jpg'
        if path.exists(path.join(app.config['UPLOAD_FOLDER'], filename)):
            return send_file(path.join(app.config['UPLOAD_FOLDER'], filename), mimetype='image/jpeg')
        else:
            raise NotFound('Image not found')
    except NotFound as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=False)
