from flask import Flask, send_file
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER', '/path/to/static/files']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]
app.config['UPLOAD_FOLDER', 'uploads']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]

# Initialize the upload folder
app.config['UPLOAD_FOLDER'] = '/path/to/static/files'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create the upload folder if it does not exist
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Define a route for serving static assets
@app.route('/static/<path:path')
def send_static(path):
    """
    Serve a static asset from the specified path.
    
    :param path: The path to the static asset.
    :return: The static asset.
    """
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], path), mimetype='application/octet-stream')

# Define a route for uploading a file
@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Upload a file and save it to the specified path.
    
    :return: The file path of the uploaded file.
    """
    if 'file' in request.form:
        file = request.form['file']
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        return os.path.join(app.config['UPLOAD_FOLDER'], filename)
    return 'No file provided', 400

if __name__ == "__main__":
    app.run(debug=False)
