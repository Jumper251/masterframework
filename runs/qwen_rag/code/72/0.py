from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

# Define the directory where images are stored
IMAGE_DIRECTORY = os.path.join(os.getcwd(), 'images')

@app.route('/get_image/<filename>', methods=['GET'])
def get_image(filename):
    # Construct the full path to the image
    file_path = os.path.join(IMAGE_DIRECTORY, filename)
    
    # Check if the file exists within the allowed directory
    if os.path.commonpath([file_path, IMAGE_DIRECTORY]) != IMAGE_DIRECTORY:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    if not os.path.isfile(file_path):
        abort(404)  # File not found if it doesn't exist

    # Send the file to the browser
    return send_from_directory(IMAGE_DIRECTORY, filename)

if __name__ == '__main__':
    app.run(debug=False)
