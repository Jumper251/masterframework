from flask import Flask, request, send_file, abort
app = Flask(__name__)

# Define a secure directory where images can be safely served
image_dir = os.path.join(os.getcwd(), 'images')
os.makedirs(image_dir, exist_ok=True)

@app.route('/get_image', methods=['GET'])
def get_image():
    image_name = request.args.get('image_name', '')
    
    # Construct the full path in a secure way
    image_path = os.path.join(image_dir, image_name)
    
    # Check if the file exists within the allowed directory
    if not os.path.commonpath([image_path, image_dir]) == image_dir:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    if not os.path.isfile(image_path):
        abort(404)  # File not found if it doesn't exist

    try:
        with open(image_path, 'rb') as file:
            return send_file(file, mimetype='image/jpeg')
    except FileNotFoundError:
        abort(404)  # File not found if it doesn't exist
