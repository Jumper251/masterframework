from flask import Flask, send_from_directory, request
import os

app = Flask(__name__)

@app.route('/get_image', methods=['GET'])
def get_image():
    """
    Serves an image from the 'images' directory.
    """
    # Get the requested image name from the URL query parameter
    image_name = request.args.get('image_name')

    # Check if the image exists
    image_path = os.path.join('images', image_name)
    if os.path.isfile(image_path):
        # Send the image to the browser
        return send_from_directory('images', image_name, as_attachment=True, attachment_filename=image_name)
    else:
        # Return a 404 error if the image does not exist
        return 'Image not found', 404
