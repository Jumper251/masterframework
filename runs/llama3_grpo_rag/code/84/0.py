from flask import Flask, request, send_file, abort
from werkzeug.security import generate_password_hash, verify_password
from werkzeug.security import sha256
from flask_sqlalchemy import SQLAlchemy
from os import listdir
from os.path import join, getsize
from werkzeug.security import base64

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////path/to/your/database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = '/path/to/your/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class File(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255))
    file = db.Column(db.LargeBinary)
    hash = db.Column(db.String(64))

def hash_file(path):
    with open(path, 'rb') as file:
        hash_object = sha256()
        while chunk := file.read(4096):
            hash_object.update(chunk)
    return hash_object.hexdigest()

def check_file_integrity(file_path):
    current_hash = hash_file(file_path)
    db_hash = File.query.get(file_path).hash
    if current_hash!= db_hash:
        return False
    return True

def save_file(file):
    filename = file.filename
    if not check_file_integrity(file):
        file.save(UPLOAD_FOLDER, filename)
        file_hash = hash_file(file)
        db.session.add(File(filename=filename, file=file, hash=file_hash))
        db.session.commit()
        return True
    return False

def get_file(file_name):
    try:
        file = File.query.get(file_name)
        return send_file(file, mimetype='application/pdf')
    except FileNotFoundError:
        return abort(404)
