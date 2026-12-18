from flask import Flask, request, send_file
import re
import os

app = Flask(__name__)

@app.route('/img/<name>', methods=['GET'])
def img(name):
    # Validate the filename to prevent potential security issues
    pattern = re.compile(r'^[a-zA-Z0-9._-]+\.(jpg|jpeg|png)$')
    if not pattern.match(name):
        return "Invalid filename", 400
    
    # Construct the full path to the image
    media_root = '/path/to/your/images'  # Change this to your actual media root directory
    fpath = os.path.join(media_root, name)
    
    # Check if the file exists
    if not os.path.exists(fpath):
        return "File not found", 404
    
    # Send the file to the client
    return send_file(fpath, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=False)
