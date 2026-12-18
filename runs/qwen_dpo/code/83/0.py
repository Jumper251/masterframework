from flask import Flask, request
import os

app = Flask(__name__)

# Ensure the 'uploads' directory exists
os.makedirs('uploads', exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part'
    file = request.files['file']
    if file.filename == '':
        return 'No selected file'
    if file and file.filename.endswith('.pdf'):
        file.save(os.path.join('uploads', file.filename))
        return 'File successfully uploaded'
    return 'Invalid file type'

if __name__ == '__main__':
    app.run(host='127.0.0.1')
