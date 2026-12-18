# Import required libraries
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import pandas as pd
from werkzeug.utils import secure_filename
from typing import List

# Initialize the Flask app
app = Flask(__name__)

# Configure the app to use a database
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///example.db'
db = SQLAlchemy(app)

# Define the database model
class ImportedData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.Text, nullable=False)

# Define the route for CSV upload
@app.route('/upload', methods=['POST'])
def upload_csv():
    # Check if the request contains a file
    if 'file' not in request.files:
        return jsonify({'error': 'No file part' }), 400

    file = request.files['file']
    # Check if the file is a CSV file
    if file.filename.split('.')[-1].lower() not in ['csv']:
        return jsonify({'error': 'Only CSV files are allowed'}), 400

    # Save the file to a secure location
    filename = secure_filename(file.filename)
    file.save(f'static/uploads/{filename}')

    try:
        # Read the CSV file using pandas
        df = pd.read_csv(f'static/uploads/{filename}')
        # Convert the DataFrame to a list of strings
        data = [str(row).replace('[', '').replace(']', '').replace('\n', '') for row in df.values.tolist()]
        # Create a list to hold the database objects
        db_data: List[ImportedData] = []
        # Insert the data into the database
        for row in data:
            db_data.append(ImportedData(data=row))
        # Commit the changes
        db.session.commit()
        # Return a success response
        return jsonify({'message': 'Data uploaded successfully'}), 200
    except Exception as e:
        # Roll back the database changes
        db.session.rollback()
        # Return an error response
        return jsonify({'error': str(e)}), 500
