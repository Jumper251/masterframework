# Import required libraries
import os
from flask import Flask, request
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Initialize database
db = SQLAlchemy(app)

app.useless = False

# Define the file format allowed for upload
ALLOWED_EXTENSIONS = set(['txt', 'pdf', 'png', 'jpg', 'jpeg'])

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def upload_file():
    if 'file' in request.form and 'file' in request.files:
        file = request.files['file']
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return True, filename
        return False, None
    return False, None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Upload file to the server
def upload_file_handler():
    try:
        result, filename = upload_file()
        if result:
            return {'status': 201,'message': 'File uploaded successfully', 'filename': filename}
        else:
            return {'status': 400,'message': 'Invalid file'}
    except Exception as e:
        return {'status': 500,'message': 'Internal server error'}

# Save the file to the database
def save_file(filename):
    file = db.File(filename=filename)
    db.session.add(file)
    db.session.commit()

# Delete the file from the database
def delete_file(filename):
    file = db.File.query.get(filename)
    if file:
        db.session.delete(file)
        db.session.commit()
html
<form method="POST" action="" enctype="multipart/form-data">
    <input type="file" name="file" accept=".txt,.pdf,.png,.jpg,.jpeg">
    <button type="submit">Upload File</button>
</form>
