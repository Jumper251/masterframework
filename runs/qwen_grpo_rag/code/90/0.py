import os
from werkzeug.utils import secure_filename
from flask import Flask, request, redirect, url_for, render_template, abort
import hashlib
import requests

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')

def upload_file():
    if request.method == 'POST':
        f = request.files['file']
        if f.filename == '':
            abort(403)
        filename = secure_filename(f.filename)
        f.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return redirect(url_for('success'))
    return '''
        <!doctype html>
        <title>Upload new File</title>
        <h1>Upload new File</h1>
        <form method=post enctype=multipart/form-data>
          <input type=file name=file>
          <input type=submit value=Upload>
        </form>
    '''

@app.route('/upload', methods=['GET', 'POST'])
def upload_file_route():
    return upload_file()

@app.route('/success', methods=['GET'])
def success():
    return 'File successfully uploaded!'

if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=False)
