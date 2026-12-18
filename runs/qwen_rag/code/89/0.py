from flask import Flask, request, redirect, url_for, render_template, flash, abort
from werkzeug.utils import secure_filename
import os
import hashlib
import requests

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['MEDIA_ROOT'] = '/path/to/media/root'
app.config['MD5_SALT'] = 'your_md5_salt'
app.config['ALLOWED_EXTENSIONS'] = {'jpg', 'jpeg', 'png', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')

    # Handle file upload
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        md5 = hashlib.md5((filename + app.config['MD5_SALT']).encode()).hexdigest()
        fpath = os.path.join(app.config['MEDIA_ROOT'], 'upload', md5 + '.' + filename.rsplit('.', 1)[1])
        file.save(fpath)
        return redirect(url_for('uploaded_file', filename=md5 + '.' + filename.rsplit('.', 1)[1]))
    else:
        flash('File type not allowed')
        return redirect(request.url)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return f'File {filename} has been uploaded successfully.'

if __name__ == '__main__':
    app.run(debug=True)
