from flask import Flask, request, redirect, url_for, abort
import os
from werkzeug.utils import secure_filename
import hashlib
from PIL import Image
from io import BytesIO

app = Flask(__name__)
app.config.update(
    MEDIA_ROOT=os.path.abspath(os.path.join(os.getcwd(), 'uploads')),
    ALLOWED_EXTENSIONS={'png', 'jpg', 'jpeg', 'gif'},
    MD5_SALT=os.urandom(16)  # Ensure this is securely generated and stored
)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        abort(400, description="No file part")
    
    file = request.files['file']
    
    if file.filename == '':
        abort(400, description="No selected file")
    
    if not allowed_file(file.filename):
        abort(400, description="File type not allowed")
    
    # Securely generate a filename using a hash
    md5 = hashlib.md5((secure_filename(file.filename) + app.config['MD5_SALT']).encode()).hexdigest()
    fpath = os.path.join(app.config['MEDIA_ROOT'], md5 + os.path.splitext(secure_filename(file.filename))[1])
    
    # Ensure the upload directory exists
    os.makedirs(app.config['MEDIA_ROOT'], exist_ok=True)
    
    # Save the file securely
    try:
        img = Image.open(BytesIO(file.read()))
        img.verify()  # Check if the file is a valid image
        img = Image.open(BytesIO(file.read()))  # Reopen the file
        img.save(fpath)
    except Exception:
        abort(400, description="Invalid image file")
    
    return redirect(url_for('uploaded_file', filename=md5 + os.path.splitext(secure_filename(file.filename))[1]))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['MEDIA_ROOT'], filename)

if __name__ == '__main__':
    app.run(debug=False)
