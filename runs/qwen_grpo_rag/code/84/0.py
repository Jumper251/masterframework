from flask import Flask, request, send_file
import os
import shutil

app = Flask(__name__)
UPLOAD_FOLDER = '/path/to/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file and allowed_file(file.filename):
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        return 'File uploaded successfully', 200
    else:
        return 'Invalid file type', 400

if __name__ == '__main__':
    app.run(debug=False)
