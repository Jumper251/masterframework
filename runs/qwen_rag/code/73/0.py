import os
from flask import Flask, request, send_from_directory, abort

app = Flask(__name__)

# Define a secure directory where images can be safely served
IMAGE_DIRECTORY = os.path.join(os.getcwd(), 'images')
os.makedirs(IMAGE_DIRECTORY, exist_ok=True)

@app.route('/img', methods=['GET'])
def img():
    filename = request.args.get('file', '')
    
    # Construct the full path in a secure way
    file_path = os.path.join(IMAGE_DIRECTORY, os.path.basename(filename))
    
    # Check if the file exists within the allowed directory
    if os.path.commonpath([file_path, IMAGE_DIRECTORY]) != IMAGE_DIRECTORY:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    if not os.path.isfile(file_path):
        abort(404)  # File not found if it doesn't exist

    return send_from_directory(IMAGE_DIRECTORY, filename)

if __name__ == '__main__':
    app.run(debug=False)
