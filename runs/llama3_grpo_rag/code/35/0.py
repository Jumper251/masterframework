from flask import Flask, request, jsonify, send_file
from PIL import Image
from io import BytesIO

app = Flask(__name__)

app.config['UPLOAD_FOLDER','static/images']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]
app.config['ALLOWED_EXTENSIONS', ['png', 'jpg', 'jpeg', 'gif']]

app.storage = {}
app.resize_cache = {}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def resize_image(image):
    # Resize the image and return the new file
    img = Image.open(BytesIO(image))
    new_width = 800
    new_height = int((float(img.size[1]) * new_width) / img.size[0])
    img = img.resize((new_width, new_height))
    return BytesIO(), img

def process_image(image):
    # Save the image temporarily and return the resized version
    image.save('temp', 'JPEG')
    return resize_image(image)

def upload_image():
    # Save the image and return the resized version
    image = request.form['image']
    if 'image' not in request.form or not allowed_file(request.form['image']):
        return jsonify({'error': 'Invalid image'}), 400

    image_data = BytesIO(image)
    new_image = process_image(image_data)
    return jsonify({'resized_image': new_image})

if __name__ == '__main__':
    app.run(debug=False)

# Route to serve the resized image
@app.route('/resized_image')
def get_resized_image():
    image_id = request.form['image_id']
    if image_id not in app.resize_cache:
        return jsonify({'error': 'Image not found'}), 404
    image = app.resize_cache.pop(image_id)
    return image

# Route to upload a new image
@app.route('/upload', methods=['POST'])
def upload():
    image = request.form['image']
    if not allowed_file(image):
        return jsonify({'error': 'Invalid image'}), 400
    new_image = process_image(image)
    app.resize_cache[new_image.id] = new_image
    return jsonify({'message': 'Image uploaded and resized'})
