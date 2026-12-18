import os
import mysql.connector
from mysql.connector import errorcode
from mysql.connector import pooling
from mysql.connector import error
from flask import Flask, request, send_file
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)

# MySQL Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] ='mysql://user:password@localhost/database'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Create a MySQL connection pool
app.config['SQLALCHEMY_POOL_SIZE'] = 5
app.config['SQLALCHEMY_MAX_OVERFLOW'] = 0

# Initialize the MySQL connection pool
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

class File(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255))
    file_path = db.Column(db.String(255))

# Create a session for the MySQL connection pool
from sqlalchemy import create_engine

engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'])

def upload_pdf():
    try:
        file = request.files['file']
        if file:
            file.filename = file.filename.split('.')[0] + '.pdf'
            file.save(os.path.join('uploads', file.filename))
            db.session.add(File(file_name=file.filename, file_path='uploads/' + file.filename))
            db.session.commit()
            return True
    except errorcode as e:
        print(f"Error uploading file: {e}")
        return False
    finally:
        db.session.rollback()

def get_pdf_path(file_id):
    try:
        file = File.query.get(file_id)
        if file:
            return file.file_path
        return None
    except errorcode as e:
        print(f"Error getting file path: {e}")
        return None

def download_pdf(file_id):
    try:
        file_path = get_pdf_path(file_id)
        if file_path:
            return send_file(file_path, mimetype='application/pdf')
        return "File not found", 404
    except errorcode as e:
        print(f"Error downloading file: {e}")
        return "Error downloading file", 500
