from flask import Flask, request, send_file
from PIL import Image
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
RESIZED_FOLDER = 'resized'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESIZED_FOLDER, exist_ok=True)

@app.route('/resize', methods=['POST'])
def resize_image():
    if 'image' not in request.files:
        return "No image part", 400
    
    file = request.files['image']
    
    if file.filename == '':
        return "No selected file", 400
    
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        
        with Image.open(filepath) as img:
            img = img.resize((300, 300))  # Resize to 300x300 pixels
            resized_filepath = os.path.join(RESIZED_FOLDER, file.filename)
            img.save(resized_filepath)
        
        return send_file(resized_filepath, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=True)
