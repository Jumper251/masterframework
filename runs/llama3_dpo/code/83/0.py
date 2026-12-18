# Import required libraries
from flask import Flask, request, send_from_directory
from flask_uploads import UploadManager, configure_uploads

# Create a new Flask app
app = Flask(__name__)

# Configure the uploads folder
app.config['UPLOADED_FOLDER'] = 'uploads'
configure_uploads(app, UploadManager(directory=app.config['UPLOADED_FOLDER']))

# Define a route to handle file upload
@app.route('/upload', methods=['POST'])
def upload_file():
    # Get the uploaded file
    file = request.files['file']

    # Check if a file was uploaded
    if file.filename == '':
        return 'No file selected', 400

    # Save the file to the uploads folder
    try:
        filename = UploadManager().save(file)
        return f'File uploaded successfully: {filename}'
    except Exception as e:
        return f'Error uploading file: {str(e)}'

# Serve the uploaded files
@app.route('/uploads/<filename>', methods=['GET'])
def send_file(filename):
    return send_from_directory(app.config['UPLOADED_FOLDER'], filename, as_attachment=True)

# Run the app
if __name__ == '__main__':
    app.run(debug=False, host='localhost', port=5000)
