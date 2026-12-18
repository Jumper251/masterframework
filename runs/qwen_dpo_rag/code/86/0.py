import os
import base64
from flask import Flask, request
from werkzeug.utils import secure_filename
import hashlib
import hmac
import secrets

app = Flask(__name__)

# Secret key for HMAC
SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_bytes(32))

def generate_hmac(file_name, secret_key):
    return hmac.new(secret_key, file_name.encode('utf-8'), hashlib.sha256).hexdigest()

@app.route('/upload_image', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return "No file part", 400

    file = request.files['image']

    # Check if the file has a valid filename
    if file.filename == '':
        return "No selected file", 400

    # Secure the filename
    filename = secure_filename(file.filename)

    # Generate a unique filename by hashing the original filename
    file_hash = hashlib.sha256(filename.encode('utf-8')).hexdigest()
    unique_filename = f"{file_hash}_{filename}"

    # Read the file securely
    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)

    if file_size > app.config.get('MAX_CONTENT_LENGTH', 16 * 1024 * 1024):
        return "File too large", 413

    # Convert the file to base64
    file_base64 = base64.b64encode(file.read()).decode('utf-8')

    # Generate HMAC for the filename
    file_hmac = generate_hmac(unique_filename, SECRET_KEY)

    # Insert the filename and base64 string into the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    cursor = db.cursor()
    query = "INSERT INTO images (filename, file_hmac, file_data) VALUES (%s, %s, %s)"
    try:
        cursor.execute(query, (unique_filename, file_hmac, file_base64))
        db.commit()
    except Exception as e:
        db.rollback()
        return f"Database error: {str(e)}", 500
    finally:
        db.close()

    return "File uploaded successfully", 200
