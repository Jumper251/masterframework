from flask import Flask, send_file, abort
import os

app = Flask(__name__)

@app.route('/get_image', methods=['GET'])
def get_image():
    img_name = 'image.jpg'  # Replace 'image.jpg' with the desired image file
    img_path = os.path.join('static', 'images', img_name)

    if os.path.exists(img_path):
        return send_file(img_path, as_attachment=True)
    else:
        abort(404)