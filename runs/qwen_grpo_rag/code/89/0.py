from flask import Flask, request, redirect, url_for, render_template
import hashlib
import os
from werkzeug.utils import secure_filename
import shutil

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = '/path/to/the/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    
    # Check if the post request has the file part
    if 'file' not in request.files:
        abort(400)
    file = request.files['file']
    
    # If the user does not select a file, the browser submits an empty file without a filename.
    if file.filename == '':
        abort(400)
    
    if file and allowed_file(file.filename):
        md5 = hashlib.md5(file.filename + app.config['MD5_SALT']).hexdigest()
        fpath = os.path.join(app.config['UPLOAD_FOLDER'], md5 + os.path.splitext(file.filename)[1])
        
        # Save the file securely
        file.save(fpath)
        
        return redirect(url_for('success'))
    
    return redirect(url_for('error'))

@app.route('/success', methods=['GET'])
def success():
    return "File uploaded successfully", 200

@app.route('/error', methods=['GET'])
def error():
    return "Error uploading file", 400

if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=False)
