import os
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
import mysql.connector
from mysql.connector import Error
from PyPDF2 import PdfReader

# Initialize Flask app
app = Flask(__name__)

# MySQL Configuration
config = {
    'host': 'localhost',
    'database': 'your_database',
    'user': 'your_user',
    'password': 'your_password'
}

# Function to connect to MySQL database
def create_connection():
    try:
        connection = mysql.connector.connect(**config)
        return connection
    except Error as e:
        print(f"Error: {e}")

# Function to upload PDF file
def upload_pdf():
    # Get uploaded file
    uploaded_file = request.files['file']

    # Check if file is a PDF
    if uploaded_file.filename.endswith('.pdf'):
        # Save file to uploads folder
        filename = secure_filename(uploaded_file.filename)
        filepath = os.path.join('uploads', filename)
        uploaded_file.save(filepath)

        # Connect to MySQL database
        connection = create_connection()

        # Insert filepath into database
        cursor = connection.cursor()
        query = "INSERT INTO pdfs (filepath) VALUES (%s)"
        cursor.execute(query, (filepath,))
        connection.commit()
        cursor.close()
        connection.close()

        # Return filepath for downloading
        return filepath
    else:
        return "Error: File is not a PDF"

# Function to download PDF file
def download_pdf(filepath):
    return send_file(filepath, as_attachment=True)

# Route for uploading PDF file
@app.route('/upload', methods=['POST'])
def upload_handler():
    return upload_pdf()

# Route for downloading PDF file
@app.route('/download/<string:filepath>', methods=['GET'])
def download_handler(filepath):
    return download_pdf(filepath)

# Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)