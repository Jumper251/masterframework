html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>PDF Upload</title>
</head>
<body>
    <h1>Upload PDF</h1>
    <form action="/upload" method="post" enctype="multipart/form-data">
        Select PDF to upload:
        <input type="file" name="file">
        <input type="submit" value="Upload">
    </form>
</body>
</html>
from flask import Flask, request, redirect, url_for
import os
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file and file.filename.endswith('.pdf'):
        filename = str(uuid.uuid4()) + '.pdf'
        file.save(os.path.join(UPLOAD_FOLDER, filename))
        return 'File successfully uploaded', 200
    else:
        return 'Invalid file type', 400

if __name__ == '__main__':
    app.run(debug=False)
