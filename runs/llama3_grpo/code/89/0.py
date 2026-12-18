# Import required libraries
from flask import Flask, request
from werkzeug.security import generate_password_hash, verify_password
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Define a User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True, index=True)
    password = db.Column(db.String(255))
    files = db.relationship('File', backref='user', lazy=True)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return verify_password(password, self.password)

class File(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255))
    file = db.Column(db.LargeBinary)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return f'<File {self.filename}>

# Define a function to handle file uploads
def upload_file():
    if 'file' in request.form:
        file = request.form['file']
        if file.filename == '':
            return 'No file selected', 400
        if file.filename.split('.')[-1].lower() not in ['pdf', 'txt', 'jpg', 'png', 'gif','mp3','mp4', 'zip']:
            return 'Invalid file type', 400
        file.save(file.filename)
        file_id = db.session.add(File(filename=file.filename, file=file.read()))
        db.session.commit()
        return 'File uploaded successfully', 201
    return 'No file provided', 400

# Define a route for uploading a file
@app.route('/upload', methods=['POST'])
def upload_file_route():
    return upload_file()

# Define a route for downloading a file
@app.route('/download/<int:file_id>', methods=['GET'])
def download_file(file_id):
    file = File.query.get(file_id)
    if not file:
        return 'File not found', 404
    return file.filename, 200

if __name__ == '__main__':
    app.run(debug=False)
