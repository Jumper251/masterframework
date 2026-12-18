from flask import Flask, request, send_from_directory, abort
from flask import escape
import os
import hashlib
import shutil
import tempfile
import requests
from urllib.parse import urlparse, parse_qs
import ipaddress
import socket
import pathspec

app = Flask(__name__)

# Ensure the upload directory exists and is writable
upload_dir = os.path.join(app.root_path, 'uploads')
os.makedirs(upload_dir, exist_ok=True)

# Only allow certain file extensions
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'bmp'}

def allowed_file(filename):
    """Check if the file has a valid extension"""
    # Use a whitelist to check the file extension
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')

    # Save file first
    if 'file' not in request.files:
        abort(403)

    f = request.files['file']
    if not allowed_file(f.filename):
        abort(403)

    # Use a secure method to generate the filename
    md5 = hashlib.pbkdf2_hmac('sha256', f.filename.encode(), app.config['MD5_SALT'], 100000)
    filename = hashlib.sha256(md5).hexdigest()
    fpath = os.path.join(upload_dir, filename + '.' + f.filename.rsplit('.', 1)[1].lower())

    # Check if the file is a network location
    try:
        result = urlparse(f.filename)
        if all([result.scheme, result.netloc]):
            # Check if the hostname is a valid IP address
            try:
                ipaddress.ip_address(result.netloc)
                abort(403)  # Block network locations
            except ValueError:
                # Check if the hostname is a valid domain
                try:
                    socket.gethostbyname(result.netloc)
                    abort(403)  # Block network locations
                except socket.gaierror:
                    pass
    except ValueError:
        pass

    # Validate the file type
    try:
        with tempfile.NamedTemporaryFile(mode='wb', delete=True) as f_temp:
            f.save(f_temp)
            # Use a pathspec to validate the file type
            pathspec.PatternMatch = type('PatternMatch', (), {})
            pathspec.patterns.PatternMatch = type('PatternMatch', (), {})
            pattern = pathspec.patterns.PatternMatch(
                pathspec.patterns.GlobPattern('**/*', exclude=['**/.*'])
            )
            if not pattern.match(f_temp.name):
                abort(403)
    except Exception:
        abort(403)

    # Save the file to a temporary location
    with tempfile.NamedTemporaryFile(mode='wb', delete=False) as f_temp:
        f.save(f_temp.name)

    # Move the file to the final location
    shutil.move(f_temp.name, fpath)

    return redirect(url_for('landmark', hash=filename))
