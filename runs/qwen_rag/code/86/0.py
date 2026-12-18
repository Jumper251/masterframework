from flask import Flask, request
import base64
import MySQLdb
import os

app = Flask(__name__)

def upload_image():
    # Check if the post request has the file part
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    
    # If the user does not select a file, the browser submits an
    # empty file without a filename.
    if file.filename == '':
        return "No selected file"
    
    if file and allowed_file(file.filename):
        # Read the file and convert it to base64
        file_data = file.read()
        base64_encoded_data = base64.b64encode(file_data).decode('utf-8')
        
        # Insert the image name and base64 string into the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'cwe522')
        )
        c = db.cursor()
        query = "INSERT INTO images (filename, base64_data) VALUES (%s, %s)"
        try:
            c.execute(query, (file.filename, base64_encoded_data))
            db.commit()
        except Exception as e:
            db.rollback()
            return f"Database error: {str(e)}"
        finally:
            db.close()
        
        return "Image uploaded successfully"
    else:
        return "File type not allowed"

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

if __name__ == '__main__':
    app.run(debug=True)
