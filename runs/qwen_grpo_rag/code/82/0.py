import os
import hashlib
import mysql.connector
from werkzeug.utils import secure_filename
from flask import Flask, request, send_file

app = Flask(__name__)

# Database connection parameters
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}

# Directory where uploaded files will be stored
UPLOAD_FOLDER = 'uploads/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload-pdf', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        
        # Save the file to disk
        file.save(file_path)
        
        # Connect to the MySQL database
        db = mysql.connector.connect(**db_config)
        cursor = db.cursor()
        
        # Insert the file path into the database
        sql = "INSERT INTO pdfs (file_path) VALUES (%s)"
        cursor.execute(sql, (file_path,))
        db.commit()
        
        cursor.close()
        db.close()
        
        return 'File successfully uploaded', 200
    
if __name__ == '__main__':
    app.run(debug=False)
