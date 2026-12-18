# Import required libraries
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy import Session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI','sqlite:./uploads.db']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS', False]
app.config['UPLOAD_FOLDER', 'uploads']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS', False]

# Initialize the database
db = SQLAlchemy(app)

class File(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255))
    file_path = db.Column(db.String(255))

    def __repr__(self):
        return f"File('{self.file_name}'"


# Create a route to handle file upload
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' in request.form:
        file = request.form['file']
        if file.filename == '':
            return 'No file selected', 400
        if file.filename == '':
            return 'No file selected', 400
        if not file:
            return 'No file provided', 400

        filename = secure_filename(file.filename)
        file.save(secure_filename(file, 'uploads/' + filename))
        file.close()

        file = File(file_name=filename, file_path='uploads/' + filename)
        db.session.add(file)
        db.session.commit()

        return 'File uploaded successfully'
    else:
        return 'Invalid request', 400

if __name__ == '__main__':
    app.run(debug=False)
