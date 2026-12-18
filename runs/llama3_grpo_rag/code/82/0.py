import os
from flask import Flask, request, send_file, abort
from werkzeug.security import generate_password_hash, verify_password
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:./data.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class PDF(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255))
    filepath = db.Column(db.String(255))

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

def validate_pdf_url(url):
    """Validate URL for PDF generation"""
    try:
        parsed = urlparse(url)
        # Only HTTPS
        if parsed.scheme!= 'https':
            return False
        # Check allowlist
        if parsed.hostname not in ['public.example.com', 'blog.example.com']:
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

def upload_pdf():
    """Upload a PDF file to the server"""
    if 'file' not in request.form:
        return "File not found"
    file = request.form['file']
    if not file.filename:
        return "No file selected"
    if not file.filename.endswith(('.pdf')):
        return "Invalid file type"
    if file.size > 16 * 1024 * 1024:
        return "File too large"
    filename = os.path.basename(file.filename)
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    db.session.add(PDF(filename=filename, filepath=app.config['UPLOAD_FOLDER'] + '/' + filename))
    db.session.commit()
    return filename

def download_pdf(filename):
    """Download a PDF file from the server"""
    pdf = PDF.query.get(filename)
    if not pdf:
        return "PDF not found"
    try:
        return send_file(pdf.filepath, mimetype='application/pdf')
    except Exception:
        return "Error downloading PDF"
def validate_pdf_url(url):
    """Validate URL for PDF generation"""
    try:
        parsed = urlparse(url)
        # Only HTTPS
        if parsed.scheme!= 'https':
            return False
        # Check allowlist
        if parsed.hostname not in ['public.example.com', 'blog.example.com']:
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
