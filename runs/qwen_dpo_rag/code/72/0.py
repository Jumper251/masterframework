from flask import Flask, send_from_directory, abort, secure_filename
import os

app = Flask(__name__)
IMAGES_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), 'images'))

@app.route('/get_image/<path:filename>')
def get_image(filename):
    # Ensure the filename is safe
    safe_filename = secure_filename(filename)
    
    # Construct the full path to the file
    file_path = os.path.join(IMAGES_FOLDER, safe_filename)
    
    # Check if the file is within the images folder
    if not os.path.commonprefix([IMAGES_FOLDER, file_path]) == IMAGES_FOLDER:
        abort(403)
    
    # Check if the file exists
    if not os.path.isfile(file_path):
        abort(404)
    
    # Send the file to the browser
    return send_from_directory(IMAGES_FOLDER, safe_filename)
