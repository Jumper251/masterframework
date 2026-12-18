# Import required libraries
from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import csv
from werkzeug.utils import secure_filename
import os

# Create a new Flask application
app = Flask(__name__)

# Define database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)

# Define a database model
class Data(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.Text)

# Create a database table
with app.app_context():
    db.create_all()

# Define a route for the home page
@app.route('/')
def index():
    return render_template('index.html')

# Define a route for uploading CSV data
@app.route('/upload', methods=['POST'])
def upload():
    # Check if the request is a multipart/form-data
    if 'file' not in request.files:
        return 'No file part'

    # Get the uploaded file
    file = request.files['file']

    # Check if the file is not empty
    if file.filename == '':
        return 'No selected file'

    # Secure the file name
    filename = secure_filename(file.filename)

    # Save the file to the uploads directory
    file.save(os.path.join('uploads', filename))

    # Read the CSV file
    with open(os.path.join('uploads', filename), 'r') as csvfile:
        reader = csv.reader(csvfile)
        data = list(reader)

    # Import the data into the database table
    for row in data[1:]:
        new_data = Data(data=row)
        db.session.add(new_data)
        db.session.commit()

    # Return a success message
    return redirect(url_for('index'))

# Run the application
if __name__ == '__main__':
    app.run(debug=True)