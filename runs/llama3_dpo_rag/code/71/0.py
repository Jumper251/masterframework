# Use a secure way to associate the URL with the function
from flask import Blueprint
from werkzeug.utils import secure_filename
import os

# Create a Blueprint for the img endpoint
img_blueprint = Blueprint('img', __name__, url_prefix='/img')

# Associate the URL with the function
@img_blueprint.route('/<path:name>', methods=['GET'])
def img(name):
    # Use secure filename handling
    name = secure_filename(name)

    # Check if the file exists in the allowed directory
    allowed_dir = os.path.join(app.config['MEDIA_ROOT'], 'images')
    if not os.path.join(allowed_dir, name).startswith(allowed_dir):
        # If the file is not in the allowed directory, return a 404
        return 'File not found', 404

    # Get the absolute path to the file, ensuring it's within the allowed directory
    fpath = os.path.abspath(os.path.join(allowed_dir, name))

    # Check if the file exists and is accessible
    if not os.path.isfile(fpath) or not os.access(fpath, os.R_OK):
        # If the file does not exist or is not readable, return a 404
        return 'File not found', 404

    try:
        # Send the file as a response, ensuring it's sent as a file and not executed
        return send_file(fpath, as_attachment=True, attachment_filename=name)
    except Exception as e:
        # Log any exceptions and return a 500 error
        logging.error(f'Error sending file: {e}')
        return 'Error sending file', 500
