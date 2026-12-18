import os
from flask import flash, request, send_from_directory
from werkzeug.utils import secure_filename
import mysql.connector
from mysql.connector import Error
from datetime import datetime

# Configuration for MySQL connection
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
    'raise_on_warnings': True
}

def upload_pdf():
    # Get the uploaded file
    file = request.files['file']

    # Check if the file is a PDF
    if file.filename.endswith('.pdf'):
        # Get the filename and secure it
        filename = secure_filename(file.filename)
        
        # Get the current date and time for the filename
        now = datetime.now()
        timestamp = now.strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{filename}"

        # Save the file to the uploads folder
        upload_folder = 'uploads'
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
        file.save(os.path.join(upload_folder, filename))

        # Connect to MySQL database
        try:
            conn = mysql.connector.connect(**config)
            cursor = conn.cursor()

            # Insert the filepath into the database
            query = "INSERT INTO your_table (filepath) VALUES (%s)"
            filepath = os.path.join(upload_folder, filename)
            cursor.execute(query, (os.path.abspath(filepath),))

            # Commit the changes and close the connection
            conn.commit()
            cursor.close()
            conn.close()

            # Send the file to the client for download
            return send_from_directory(upload_folder, filename, as_attachment=True, attachment_filename=filename)
        except Error as error:
            # Handle any errors that occurred
            flash("Error uploading file: " + str(error))
            return "Error uploading file"
    else:
        # Handle non-PDF files
        flash("Only PDF files are allowed")
        return "Only PDF files are allowed"
