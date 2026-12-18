from flask import Flask, request, send_file, abort
import os
from urllib.parse import urlparse

app = Flask(__name__)

# Define a route to serve static assets
@app.route('/serve-static/<path:path>')
def serve_static(path):
    """
    Serve static assets based on a file path from the URL.
    
    :param path: The path to the static asset.
    :return: The static asset.
    """
    # Get the base directory for serving static assets
    base_dir = '/var/www/static'
    
    # Prevent directory traversal attack by checking if the resolved path starts with the base directory
    if not os.path.commonpath([base_dir]) == os.path.commonpath([base_dir, os.path.abspath(os.path.join(base_dir, path))]):
        return abort(400)
    
    # Join the base directory and the path to get the absolute path of the static asset
    asset_path = os.path.abspath(os.path.join(base_dir, path))
    
    # Check if the file exists and is not a directory
    if not os.path.isfile(asset_path):
        return abort(404)
    
    # Serve the static asset
    return send_file(asset_path, mimetype='application/octet-stream')
