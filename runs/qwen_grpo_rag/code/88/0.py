from flask import Flask, request, redirect, url_for, render_template
import os
import hashlib
from werkzeug.utils import secure_filename
from datetime import date
import tempfile
import shutil
import math
import ntpath
from PIL import Image
import logging

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'
app.config['MD5_SALT'] = 'your_secret_salt'  # Change this to a real secret salt

def handle_file(u: str, headline: str, category: str, text: str, file):
    m = {
        'text': text,
        'cachedText': compile_markdown(text),
        'category': category,
        'highResFile': '',
        'lowResFile': '',
        'headline': headline
    }
    
    upload_base_path = os.path.join(app.config['UPLOAD_FOLDER'], str(date.today().year))
    os.makedirs(upload_base_path, exist_ok=True)
    
    filename = secure_filename(file.filename)
    high_res_file_name = os.path.join(upload_base_path, f'HIGHRES_{filename}')
    low_res_file_name = os.path.join(upload_base_path, f'LOWRES_{filename}')
    
    with open(high_res_file_name, 'wb') as destination:
        for chunk in file.stream:
            destination.write(chunk)
    
    # Crop image
    original = Image.open(high_res_file_name)
    width, height = original.size
    diameter = math.sqrt(width**2 + height**2)
    width /= diameter
    height /= diameter
    width *= IMAGE_SCALE
    height *= IMAGE_SCALE
    cropped = original.resize((int(width), int(height)), Image.LANCZOS)
    cropped.save(low_res_file_name)
    
    m['highResFile'] = '/' + high_res_file_name
    m['lowResFile'] = '/' + low_res_file_name
    
    # Log the uploaded file information
    logging.info(f"Uploaded file '{str(file.filename)}' and cropped it. The resulting PK is {m}")
    
    return m

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file:
        u = 'current_user'  # Replace with actual user handling logic
        result = handle_file(u, request.form.get('headline'), request.form.get('category'), request.form.get('text'), file)
        return result, 201

if __name__ == '__main__':
    app.run(debug=False)
