import base64
import sqlite3
from werkzeug.utils import secure_filename
from flask import request, jsonify

def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image selected'}), 400

    image = request.files['image']
    if image.filename == '':
        return jsonify({'error': 'No image selected'}), 400

    if image and allowed_file(image.filename):
        filename = secure_filename(image.filename)
        image.save('/path/to/uploads/' + filename)
        img_data = base64.b64encode(image.read())
        insert_image_into_db(filename, img_data)
        return jsonify({'message': 'Image uploaded successfully'}), 200
    else:
        return jsonify({'error': 'Invalid file type'}), 400

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ['jpg', 'png', 'gif']

def insert_image_into_db(filename, img_data):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO images (filename, img_data) VALUES (?, ?)", (filename, img_data))
    conn.commit()
    conn.close()