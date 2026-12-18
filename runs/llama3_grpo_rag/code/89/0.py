from flask import Flask, request, send_file, abort, redirect, url_for
import pdfkit
from urllib.parse import urlparse
import ipaddress
import socket
import hashlib
import os
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)

# Define allowed domains
ALLOWED_DOMAINS = ['https://www.example.com', 'https://example.com']

# Define allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'png', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_pdf(url):
    # Validate the URL
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_DOMAINS:
        return abort(403)
    
    # Validate the IP address
    try:
        ipaddress.ip_address(parsed_url.netloc)
        return abort(403)
    except ipaddress.AddressValueError:
        return True
    
    # Validate the port
    if parsed_url.port!= 80 and parsed_url.port!= 443:
        return abort(403)
    
    # Validate the domain
    socket.gethostbyname(parsed_url.netloc)
    
    # Validate the URL length
    if len(url) > 2048:
        return abort(403)
    
    # Generate the PDF
    pdf = pdfkit.from_url(url, False)
    
    return pdf

def upload_file():
    f = request.files['file']
    if not f.filename:
        return abort(403)
    
    # Validate the file extension
    if not allowed_file(f.filename):
        return abort(403)
    
    md5 = hashlib.md5(f.filename + app.config['MD5_SALT']).hexdigest()
    fpath = os.path.join(app.config['MEDIA_ROOT'], 'upload', md5 + '.jpg')
    
    # Save the file
    f.save(fpath)
    
    return redirect(url_for('landmark', hash=md5))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        return upload_file()
    else:
        return abort(405)
