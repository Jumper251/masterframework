# Import necessary libraries
from flask import Flask, request, send_file
import os
from werkzeug.utils import secure_filename

# Create a new Flask application
app = Flask(__name__)

# Define the upload folder path
UPLOAD_FOLDER = 'uploads'

# Make the uploads folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Configure the upload folder
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Define a route for file upload
@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the file is uploaded
    if 'file' not in request.files:
        return {"error": "No file part"}, 400

    # Get the uploaded file
    file = request.files['file']

    # If user does not select file, browser also
    # submits an empty part without filename
    if file.filename == '':
        return {"error": "No selected file"}, 400

    # Check if the file is a PDF
    if not file.filename.endswith('.pdf'):
        return {"error": "Only PDF files are allowed"}, 400

    # Make the filename secure
    filename = secure_filename(file.filename)

    # Save the file to the uploads folder
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    return {"message": "File uploaded successfully"}, 200

# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)