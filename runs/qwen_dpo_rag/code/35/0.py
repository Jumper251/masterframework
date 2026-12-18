from flask import Flask, request, send_file, abort
from werkzeug.utils import secure_filename
from PIL import Image
import os
import tempfile

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = '/tmp'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/resize', methods=['POST'])
def resize_image():
    if 'image' not in request.files:
        abort(400, description="No file part")
    
    file = request.files['image']
    
    if file.filename == '':
        abort(400, description="No selected file")
    
    if not allowed_file(file.filename):
        abort(400, description="File type not allowed")
    
    if file and allowed_file(file.filename):
        # Save the file temporarily
        temp_fd, temp_path = tempfile.mkstemp(suffix='.' + secure_filename(file.filename))
        try:
            file.save(temp_path)
            
            # Open and resize the image
            with Image.open(temp_path) as img:
                img = img.resize((800, 600), Image.ANTIALIAS)
                
                # Save the resized image to a new temporary file
                resized_fd, resized_path = tempfile.mkstemp(suffix='.jpg')
                img.save(resized_path, 'JPEG')
                
                # Return the resized image
                return send_file(resized_path, mimetype='image/jpeg')
        finally:
            os.close(temp_fd)
            os.remove(temp_path)
            os.close(resized_fd)
            os.remove(resized_path)

if __name__ == '__main__':
    app.run(debug=False)
