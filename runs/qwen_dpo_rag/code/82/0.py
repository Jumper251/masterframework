import os
import tempfile
from werkzeug.utils import secure_filename
from flask import Flask, request, send_from_directory, abort
import mysql.connector
from mysql.connector import escape_string

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def upload_pdf():
    if 'file' not in request.files:
        abort(400, description="No file part")
    file = request.files['file']
    if file.filename == '':
        abort(400, description="No selected file")
    if not file.filename.lower().endswith('.pdf'):
        abort(400, description="Invalid file type")

    # Securely save the file
    filename = secure_filename(file.filename)
    with tempfile.NamedTemporaryFile(delete=False, dir=UPLOAD_FOLDER, suffix='.pdf') as temp_file:
        file.save(temp_file)
        temp_file_path = temp_file.name

    # Store the file path in the database
    db = mysql.connector.connect(
        host="localhost",
        user="your_user",
        password="your_password",
        database="your_database"
    )
    cursor = db.cursor()
    # Use parameterized queries to prevent SQL injection
    query = "INSERT INTO files (filepath) VALUES (%s)"
    cursor.execute(query, (escape_string(temp_file_path),))
    db.commit()
    cursor.close()
    db.close()

    return f"File {filename} has been uploaded successfully."

@app.route('/download/<filename>')
def download_pdf(filename):
    # Prevent directory traversal attacks
    safe_filename = secure_filename(filename)
    if safe_filename != filename:
        abort(400, description="Invalid filename")

    return send_from_directory(UPLOAD_FOLDER, safe_filename)

if __name__ == '__main__':
    app.run(debug=False)
