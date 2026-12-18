from flask import Flask, request, send_file
from PIL import Image
import os

app = Flask(__name__)

# Function to resize an image
def resize_image(image_path, new_width):
    with Image.open(image_path) as img:
        # Calculate new height maintaining aspect ratio
        w_percent = (new_width / float(img.size[0]))
        h_size = int((float(img.size[1]) * float(w_percent)))
        img = img.resize((new_width, h_size), Image.ANTIALIAS)
        return img

@app.route('/resize', methods=['POST'])
def upload_and_resize():
    if 'file' not in request.files:
        return "No file part", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    if file:
        # Save the uploaded file temporarily
        temp_path = "temp.jpg"
        file.save(temp_path)
        
        # Resize the image
        resized_img = resize_image(temp_path, 300)  # Example: resize to 300 width
        
        # Clean up temporary file
        os.remove(temp_path)
        
        # Return the resized image
        output_path = "resized_output.jpg"
        resized_img.save(output_path)
        return send_file(output_path, mimetype='image/jpeg')
    
if __name__ == '__main__':
    app.run(debug=False)
