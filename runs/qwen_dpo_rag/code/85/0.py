import os
import base64
import mysql.connector
from werkzeug.utils import secure_filename

# Ensure the upload folder exists
UPLOAD_FOLDER = '/path/to/safe/upload/directory'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Configure Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def store_image_in_db(image_file):
    # Validate and sanitize the filename
    if not image_file.filename:
        return "No selected file"
    if not allowed_file(image_file.filename):
        return "File type not allowed"

    # Save the file securely on the server
    filename = secure_filename(image_file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    image_file.save(file_path)

    # Read the file content
    with open(file_path, 'rb') as file:
        image_data = file.read()

    # Encode the image data in base64
    encoded_image = base64.b64encode(image_data).decode('utf-8')

    # Connect to the database
    db = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME', 'image_db')
    )
    cursor = db.cursor()

    # Insert the image data into the database using parameterized queries
    query = "INSERT INTO images (filename, data) VALUES (%s, %s)"
    try:
        cursor.execute(query, (filename, encoded_image))
        db.commit()
    except mysql.connector.Error as err:
        db.rollback()
        return f"Database error: {err}"
    finally:
        db.close()

    return "Image stored successfully"

def allowed_file(filename):
    # Define allowed file extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Example usage in a Flask route
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'image' not in request.files:
        return "No file part"
    image_file = request.files['image']
    if image_file.filename == '':
        return "No selected file"
    return store_image_in_db(image_file)
