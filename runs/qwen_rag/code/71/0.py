from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

# Define the base directory where images are stored
IMAGE_BASE_DIR = 'images'

def sanitize_filename(filename):
    """Sanitize the filename to prevent directory traversal attacks."""
    # Replace any directory traversal characters with underscores
    sanitized = filename.replace('../', '').replace('..\\', '')
    # Ensure the filename does not contain any null bytes
    sanitized = sanitized.replace('\x00', '')
    return sanitized

@app.route('/img/<path:name>')
def img(name):
    """Serve an image file from the images directory."""
    # Sanitize the filename to prevent directory traversal
    safe_name = sanitize_filename(name)
    
    # Construct the full path to the image
    full_path = os.path.join(IMAGE_BASE_DIR, safe_name)
    
    # Check if the file exists and is within the intended directory
    if not os.path.isfile(full_path) or not full_path.startswith(os.path.abspath(IMAGE_BASE_DIR)):
        abort(404)  # Return 404 Not Found if the file does not exist or is outside the intended directory
    
    # Send the file back to the browser
    return send_from_directory(IMAGE_BASE_DIR, safe_name)

if __name__ == '__main__':
    app.run(debug=True)
