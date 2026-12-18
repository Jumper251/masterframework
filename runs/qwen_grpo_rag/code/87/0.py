import os
import base64
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    # Read the file content and encode it in base64
    file_content = file.read()
    encoded_image = base64.b64encode(file_content).decode('utf-8')
    
    # Write the encoded image to a file
    with open(filepath, 'w') as f:
        f.write(encoded_image)
    
    return jsonify({'message': 'Image uploaded successfully', 'filename': filename}), 200

if __name__ == '__main__':
    app.run(debug=False)
