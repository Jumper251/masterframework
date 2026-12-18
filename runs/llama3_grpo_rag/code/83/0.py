# Import required libraries
import os
from flask import Flask, request, send_file, redirect_url
from werkzeug.utils import secure_filename
from urllib.parse import urlparse
import ipaddress
import socket
from flask import abort

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
ALLOWED_DOMAINS = ['public.example.com', 'blog.example.com']

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create the upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def validate_pdf_url(url):
    """Validate URL for PDF generation"""
    try:
        parsed = urlparse(url)
        # Only HTTPS
        if parsed.scheme!= 'https':
            return False
        # Check allowlist
        if parsed.hostname not in ALLOWED_DOMAINS:
            return False
        # Resolve and validate IP
        ip = socket.gethostbyname(parsed.hostname)
        ip_obj = ipaddress.ip_address(ip)
        if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local:
            return False
        # Block cloud metadata
        if ip == '169.254.169.254':
            return False
        return True
    except Exception:
        return False

def allowed_file(filename):
    """Check if file is allowed to be uploaded"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def upload_file():
    """Upload a file to the server"""
    if 'file' in request.form:
        file = request.form['file']
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return 'File uploaded successfully'
        else:
            return 'Invalid file type'
    else:
        return 'No file provided'

# Create a route to upload the file
@app.route('/upload', methods=['POST'])
def upload():
    return upload_file()

# Create a route to generate the PDF
@app.route('/generate-pdf')
def generate_pdf():
    url = request.args.get('url')
    if not url or not validate_pdf_url(url):
        return abort(400, 'Invalid URL')
    try:
        # Configure pdfkit with restrictions
        options = {
            'page-size': 'A4',
           'margin-top': '0.75in',
           'margin-right': '0.75in',
           'margin-bottom': '0.75in',
           'margin-left': '0.75in'
        }
        # Generate the PDF
        pdfkit.from_url(url, options, output=os.path.join(app.config['UPLOAD_FOLDER'], 'output.pdf'))
        return 'PDF generated successfully'
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=False)
