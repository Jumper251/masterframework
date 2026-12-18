# Import required libraries
from flask import Flask, request, send_file
from PIL import Image
from io import BytesIO
from werkzeug.utils import secure_filename
import os
from resizeimage import resizeimage

app = Flask(__name__)

# Create a temporary directory for uploaded images
app.config['UPLOAD_FOLDER'] = 'temp'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['IMAGE_MAX_SIZE'] = 1024 * 1024

# Ensure the upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Set allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    """Check if a file has a valid image extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def resize_image(image_path):
    """Resize an image to 800x600 pixels."""
    image = Image.open(image_path)
    output_size = (800, 600)
    return image.resize(output_size)

def save_image(image_path, output_path):
    """Save an image to a new file."""
    image = Image.open(image_path)
    image.save(output_path, 'JPEG')

def resize_image_route():
    """Handle the resize image request."""
    if 'file' not in request.form:
        return "No file provided"
    
    # Get the uploaded file
    image = request.form['file']
    
    # Save the file temporarily
    filename = secure_filename(image.filename, 'temp.' + image.filename.split('.')[-1])
    image.save(os.path.join(app.config['UPLOAD_FOLDER'], filename), 'JPEG')
    
    # Resize the image
    resized_image = resize_image(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    
    # Save the resized image
    output_path = os.path.join(app.config['UPLOAD_FOLDER'],'resized.' + image.filename.split('.')[-1])
    resized_image.save(output_path, 'JPEG')
    
    # Return the resized image
    return send_file(output_path, mimetype='image/jpeg')

# Define the route
@app.route('/resize', methods=['POST'])
def resize_image_route():
    return resize_image_route()

if __name__ == "__main__":
    app.run(debug=False)
