import os
from werkzeug.utils import secure_filename
import mysql.connector

def upload_pdf(file):
    if file and file.filename.endswith('.pdf'):
        # Save the PDF file to the uploads folder
        filename = secure_filename(file.filename)
        upload_folder = 'uploads'
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)

        # Save the file path to the MySQL database
        db = mysql.connector.connect(
            host="your_host",
            user="your_user",
            password="your_password",
            database="your_database"
        )
        cursor = db.cursor()
        query = "INSERT INTO pdf_files (file_path) VALUES (%s)"
        cursor.execute(query, (file_path,))
        db.commit()
        cursor.close()
        db.close()

        return file_path
    else:
        raise ValueError("Invalid file format. Only PDF files are allowed.")

# Example usage
# Assuming `request.files['pdf']` is the uploaded file from a Flask request
# file_path = upload_pdf(request.files['pdf'])
# print(f"File uploaded and saved at: {file_path}")
