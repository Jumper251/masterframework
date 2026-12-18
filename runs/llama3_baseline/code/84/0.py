import os
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
from flask import jsonify
from flask import make_response
from flask import send_from_directory
from flask_cors import CORS
from pdf2image import convert_from_path
from PIL import Image
from io import BytesIO
import requests

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = './uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        
        # Convert PDF to images
        images = convert_from_path(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        for i, image in enumerate(images):
            image.save(os.path.join(app.config['UPLOAD_FOLDER'], f"{filename.split('.')[0]}_{i}.png"))
        
        return jsonify({'message': 'File uploaded successfully'}), 200
    
    return jsonify({'error': 'File not allowed'}), 400

@app.route('/downloads/<filename>', methods=['GET'])
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

@app.route('/delete/<filename>', methods=['GET'])
def delete_file(filename):
    try:
        os.remove(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return jsonify({'message': f'File {filename} deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ['pdf']

if __name__ == '__main__':
    app.run(debug=True)