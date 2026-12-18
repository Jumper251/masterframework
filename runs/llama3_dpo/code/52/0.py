# Import the necessary modules
from flask import Flask, send_from_directory
from werkzeug.utils import secure_filename

# Create a Flask application
app = Flask(__name__)

# Define a route for serving static assets
@app.route('/<path:path', methods=['GET'])
def serve_static_asset(path):
    """
    Serve a static asset from the given path.

    :param path: The path to the asset
    :return: The response to the request
    """
    # Ensure the path is secure to prevent directory traversal attacks
    path = secure_filename(path)

    # Serve the asset from a directory
    # Replace '/path/to/your/asset/directory' with your actual directory
    return send_from_directory('/path/to/your/asset/directory', path, as_attachment=False)
