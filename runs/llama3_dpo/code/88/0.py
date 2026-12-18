# Import required libraries
from flask import Flask, request, send_from_directory, jsonify
from werkzeug.security import secure_filename
import os

# Create a Flask app instance
app = Flask(__name__)

# Define the upload directory
UPLOAD_DIR = 'uploads'

# Ensure the upload directory exists
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Function to handle file upload
def upload_file():
    # Check if the request is a multipart/form-data
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']

    # Check if the file has a valid filename
    if not file.filename:
        return jsonify({'error': 'No file selected'}), 400

    # Get the file extension
    file_ext = os.path.splitext(file.filename)[1]

    # Define allowed file extensions
    allowed_extensions = ['.txt', '.pdf', '.jpg', '.png', '.jpeg', '.docx', '.xlsx', '.pptx']

    # Check if the file extension is allowed
    if file_ext not in allowed_extensions:
        return jsonify({'error': 'Invalid file type'}), 400

    # Secure the filename
    filename = secure_filename(file.filename)

    # Save the file to the upload directory
    file.save(os.path.join(UPLOAD_DIR, filename))

    # Return a success response
    return jsonify({'message': 'File uploaded successfully'}), 201

# Route to handle file upload
@app.route('/upload', methods=['POST'])
def handle_upload():
    try:
        return upload_file()
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Route to serve uploaded files
@app.route('/uploads/<filename>', methods=['GET'])
def serve_file(filename):
    return send_from_directory(UPLOAD_DIR, filename, as_attachment=True)
