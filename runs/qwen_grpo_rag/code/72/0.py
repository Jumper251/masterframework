from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

@app.route('/get_image/<path:filename>', methods=['GET'])
def get_image(filename):
    images_folder = 'path/to/images'  # Replace with your actual images folder path
    
    # Ensure the filename is safe to prevent security issues like directory traversal
    safe_filename = os.path.join(images_folder, filename)
    
    # Check if the file exists
    if not os.path.isfile(safe_filename):
        abort(404, description="Image not found")
    
    # Send the file to the browser
    return send_from_directory(images_folder, filename, as_attachment=False)

if __name__ == '__main__':
    app.run(debug=False)
