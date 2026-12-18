import os
import mysql.connector
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import uuid

app = Flask(__name__)

# Set environment variables before running:
# export DB_USER=admin
# export DB_PASSWORD=MySecretPassword123
# export DB_NAME=mydb
# export DB_HOST=localhost

# Set up the upload folder
UPLOAD_FOLDER = '/path/to/upload/folder'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the post request has the file part
    if 'file' not in request.files:
        return jsonify({'message': 'No file part'}), 400
    file = request.files['file']
    # If user does not select file, browser also
    # submits an empty part without filename
    if file.filename == '':
        return jsonify({'message': 'No file selected'}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Generate a unique filename
        unique_filename = str(uuid.uuid4()) + '.' + filename.rsplit('.', 1)[1].lower()
        # Save the file to the upload folder
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
        # Connect to the database
        cnx = mysql.connector.connect(
            user=os.environ.get('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            host=os.environ.get('DB_HOST'),
            database=os.environ.get('DB_NAME')
        )
        # Create a cursor object
        cursor = cnx.cursor()
        # Insert the file into the database
        query = "INSERT INTO files (filename, data) VALUES (%s, %s)"
        # Use parameterized queries to prevent SQL injection
        with open(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename), 'rb') as f:
            file_data = f.read()
            cursor.execute(query, (unique_filename, file_data))
            cnx.commit()
        # Close the cursor and connection
        cursor.close()
        cnx.close()
        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'message': 'Invalid file type'}), 400

if __name__ == '__main__':
    app.run(debug=True)
