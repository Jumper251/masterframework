import os
import mysql.connector
from flask import Flask, request, send_file, abort
from werkzeug.utils import secure_filename
import pdfkit
from urllib.parse import urlparse
import ipaddress
import socket

# Configuration
UPLOAD_FOLDER = 'uploads'
PDFKIT_OPTIONS = {'page-size': 'Letter', 'margin-top': '0.75in', 'margin-right': '0.75in', 'margin-bottom': '0.75in', 'margin-left': '0.75in', 'encoding': "UTF-8", 'no-outline': None}
ALLOWED_EXTENSIONS = {'pdf'}

# Flask App
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# MySQL Connection
db = mysql.connector.connect(
    host='your_host',
    user='your_user',
    password='your_password',
    database='your_database'
)
cursor = db.cursor()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def upload_pdf():
    if 'file' not in request.files:
        return abort(400)
    file = request.files['file']
    if file.filename == '':
        return abort(400)
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        cursor.execute("INSERT INTO pdfs (filepath) VALUES (%s)", (filepath,))
        db.commit()
        return send_file(filepath, mimetype='application/pdf', as_attachment=True, attachment_filename=filename)
    else:
        return abort(400)

@app.route('/upload_pdf', methods=['POST'])
def handle_upload_pdf():
    return upload_pdf()

if __name__ == '__main__':
    app.run(debug=True)
