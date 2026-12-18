from flask import Flask, request, send_file, abort
import os
import mysql.connector
from werkzeug.utils import secure_filename
from werkzeug.exceptions import BadRequest

# Define allowed file extensions
ALLOWED_EXTENSIONS = {'pdf'}

# Define the upload folder
UPLOAD_FOLDER = 'uploads'

# Initialize the Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Configure the MySQL connection
config = {
    'user': 'username',
    'password': 'password',
    'host': 'localhost',
    'database': 'database',
    'raise_on_warnings': True,
}

# Create the upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Define a function to check if a file has an allowed extension
def allowed_file(filename):
    """Check if a file has an allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Define the upload_pdf function
@app.route('/upload-pdf', methods=['POST'])
def upload_pdf():
    # Check if the request contains a file
    if 'file' not in request.files:
        abort(400, 'No file part')

    # Get the file
    file = request.files['file']

    # Check if the file is a PDF
    if not allowed_file(file.filename):
        abort(400, 'Only PDF files are allowed')

    # Securely save the file
    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    # Insert the filepath into the database
    try:
        cnx = mysql.connector.connect(**config)
        cursor = cnx.cursor()
        query = "INSERT INTO pdfs (filepath) VALUES (%s)"
        cursor.execute(query, (os.path.join(UPLOAD_FOLDER, filename),))
        cnx.commit()
        cursor.close()
        cnx.close()
    except mysql.connector.Error as err:
        # Handle the error, for example by logging it
        # For the sake of brevity, this example just aborts with a 500 error
        abort(500, 'Database error')

    # Return the ID of the newly uploaded file
    return {'id': cursor.lastrowid}, 201

# Define a function to download a PDF
@app.route('/download-pdf/<int:id>')
def download_pdf(id):
    # Get the filepath from the database
    try:
        cnx = mysql.connector.connect(**config)
        cursor = cnx.cursor()
        query = "SELECT filepath FROM pdfs WHERE id = %s"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        cnx.close()
    except mysql.connector.Error as err:
        # Handle the error, for example by logging it
        # For the sake of brevity, this example just aborts with a 404 error
        abort(404, 'File not found')

    # Check if a file was found
    if result is None:
        abort(404, 'File not found')

    # Get the filepath
    filepath = result[0]

    # Check if the file exists
    if not os.path.exists(filepath):
        abort(404, 'File not found')

    # Send the file
    return send_file(filepath, as_attachment=True, attachment_filename=os.path.basename(filepath))
