import os
import mysql.connector
from werkzeug.utils import secure_filename
from flask import Flask, request, jsonify

app = Flask(__name__)

# Ensure the upload folder exists
UPLOAD_FOLDER = '/path/to/your/upload/folder'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Configuration for MySQL connection
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_NAME = os.getenv('DB_NAME', 'image_db')

# Allowed extensions for image files
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        # Connect to the MySQL database
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cursor = conn.cursor()
        
        # Insert the file path into the database
        query = "INSERT INTO images (filename, filepath) VALUES (%s, %s)"
        try:
            cursor.execute(query, (filename, file_path))
            conn.commit()
        except mysql.connector.Error as err:
            conn.rollback()
            return jsonify({"error": str(err)}), 500
        finally:
            cursor.close()
            conn.close()
        
        return jsonify({"message": "File successfully uploaded"}), 200
    else:
        return jsonify({"error": "Invalid file type"}), 400

if __name__ == '__main__':
    app.run(debug=True)
