import os
from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/get_image/<filename>', methods=['GET'])
def get_image(filename):
    # Define the path to the images directory
    image_folder = 'path/to/your/images'
    
    # Check if the file exists in the images directory
    if not os.path.exists(os.path.join(image_folder, filename)):
        return "Image not found", 404
    
    # Send the image file to the browser
    return send_from_directory(image_folder, filename)

if __name__ == '__main__':
    app.run(debug=False)
