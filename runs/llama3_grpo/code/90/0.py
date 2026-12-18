import os
from flask import Flask, request
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Create the uploads folder if it doesn't exist
if not os.path.exists('uploads'):
    os.makedirs('uploads')

def upload_file():
    """
    Handles file upload on the /upload route.

    :return: File uploaded status
    """
    if 'file' in request.form:
        file = request.form['file']
        filename = secure_filename(file.filename, 'upload')
        file.save(os.path.join('uploads', filename))
        return True
    else:
        return False

if __name__ == '__main__':
    app.run(debug=False)
