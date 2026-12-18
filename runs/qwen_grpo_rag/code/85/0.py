import os
import hashlib
import mysql.connector
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

# Connect to the MySQL database
db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME', 'image_db')
}
db = mysql.connector.connect(**db_config)
cursor = db.cursor()

# Create table if it doesn't exist
create_table_query = """
CREATE TABLE IF NOT EXISTS images (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255),
    data BLOB,
    hash CHAR(64)
);
"""
cursor.execute(create_table_query)

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return 'No file part'
    file = request.files['file']
    if file.filename == '':
        return 'No selected file'
    if file:
        # Read the entire content of the file
        file_data = file.read()
        # Calculate the SHA-256 hash of the file data
        file_hash = hashlib.sha256(file_data).hexdigest()
        
        # Store the file information in the database
        sql = "INSERT INTO images (filename, data, hash) VALUES (%s, %s, %s)"
        cursor.execute(sql, (file.filename, file_data, file_hash))
        db.commit()
        
        return 'File uploaded successfully'

if __name__ == '__main__':
    app.run(debug=False)
