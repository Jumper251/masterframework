import os
import re
import base64
import secrets
import hashlib
from flask import Flask, request, redirect
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import mysql.connector

# Set up Flask app with secure secret key
app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_urlsafe(32)

# Set up database connection using environment variables
db_host = os.environ.get('DB_HOST', 'localhost')
db_user = os.environ.get('DB_USER')
db_password = os.environ.get('DB_PASSWORD')
db_name = os.environ.get('DB_NAME', 'cwe522')

# Set up allowed file extensions
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}

# Function to check if file has allowed extension
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Function to securely upload and store image in database
@app.route('/upload', methods=['POST'])
def upload_image():
    # Get the uploaded file
    if 'file' not in request.files:
        return "Error: no file part"

    file = request.files['file']

    # Check if the file has an allowed extension
    if not allowed_file(file.filename):
        return "Error: invalid file type"

    # Securely save the file to the local file system
    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    # Hash the filename to prevent path traversal attacks
    hashed_filename = hashlib.sha256(filename.encode()).hexdigest()

    # Connect to database using secure connection string
    cnx = mysql.connector.connect(
        host=db_host,
        user=db_user,
        password=db_password,
        database=db_name
    )
    cursor = cnx.cursor()

    # Insert the hashed filename into the database
    query = "INSERT INTO images (filename) VALUES (%s)"
    try:
        cursor.execute(query, (hashed_filename,))
        cnx.commit()
    except:
        cnx.rollback()
    finally:
        cursor.close()
        cnx.close()

    return redirect(url_for('index'))
