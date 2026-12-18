from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
from cryptography.fernet import Fernet

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = ['jpg', 'png', 'gif']
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create a secure path to the upload folder
def create_secure_path(path):
    return os.path.join(os.getcwd(), 'uploads', path)

def secure_open(filename):
    return open(create_secure_path(filename), 'rb')

def secure_close(file):
    file.close()

def get_filename_secure(filename):
    return os.path.basename(secure_open(filename).name)

def img():
    filename = request.form['filename']
    if not filename:
        return "No filename provided"
    try:
        with secure_open('images/' + filename) as file:
            return send_file(file, mimetype='image/jpeg')
    except FileNotFoundError:
        return "File not found"

# Secure decorator
def secure_open_file(func):
    def secure_open_file_wrapper(*args, **kwargs):
        filename = request.form['filename']
        if not filename:
            return "No filename provided"
        try:
            with secure_open('images/' + filename) as file:
                return send_file(file, mimetype='image/jpeg')
        except FileNotFoundError:
            return "File not found"
    return secure_open_file_wrapper

# Associate the URL of /img with the secure_open_file function
app.add_url_rule('/img', endpoint='img', view_func=secure_open_file, methods=['POST'])

if __name__ == "__main__":
    app.run(debug=False)
