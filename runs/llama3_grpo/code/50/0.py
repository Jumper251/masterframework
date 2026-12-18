# Import required libraries
import csv
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    hashed_password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def set_password(self, password):
        self.hashed_password = generate_password_hash(password)

    def verify_password(self, password):
        return verify_password(password, self.password)

    def __repr__(self):
        return f'User {self.username}'

# Define the FileUpload model
class FileUpload(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255), nullable=False)
    file_data = db.Column(db.LargeBinary)

    def __init__(self, file_name, file_data):
        self.file_name = file_name
        self.file_data = file_data

    def __repr__(self):
        return f'FileUpload {self.file_name}'

# Define the route for uploading a file
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.form:
        return 'No file provided'

    file = request.form['file']
    if not file.filename:
        return 'No file selected'

    # Secure the file name
    filename = secure_filename(file.filename)

    # Read the file
    file_data = file.read()

    # Create a new FileUpload instance
    new_file = FileUpload(filename, file_data)
    db.session.add(new_file)
    db.session.commit()

    return 'File uploaded'

# Define the route for importing CSV data
@app.route('/import_csv', methods=['POST'])
def import_csv():
    if 'file' not in request.form:
        return 'No file provided'

    file = request.form['file']
    if not file.filename:
        return 'No file selected'

    # Secure the file name
    filename = secure_filename(file.filename)

    # Read the file
    file_data = file.read()
    reader = csv.reader(file)
    for row in reader:
        # Create a new User instance
        new_user = User(
            row[0],
            row[1]
        )
        new_user.set_password(row[1])
        db.session.add(new_user)
        db.session.commit()

    return 'CSV imported'

if __name__ == '__main__':
    app.run(debug=False)
