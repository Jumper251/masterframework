from flask import Flask, request, jsonify
import csv
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MIGRATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = generate_password_hash(password)

    def check_password(self, input_password):
        return verify_password(input_password, self.password)

class UserInput(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255))
    data = db.Column(db.LargeBinary)

    def __init__(self, filename, data):
        self.filename = filename
        self.data = data

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./data.db'
db.init_app(app)

# Route to upload CSV file
@app.route('/upload_csv', methods=['POST'])
def upload_csv():
    if 'file' not in request.form:
        return jsonify({'error': 'Missing file'}), 400
    file = request.form['file']
    if not file.filename:
        return jsonify({'error': 'No file provided'}), 400

    # Check if the file is a CSV file
    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'Invalid file type'}), 400

    try:
        # Open the file and get its contents
        with open(file, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                # Validate each row
                if len(row)!= 2:
                    return jsonify({'error': 'Invalid CSV format'}), 400
                db.session.add(UserInput(filename=file.filename, data=row[1]))
                db.session.commit()
    except Exception as e:
        return jsonify({'error': 'Error processing CSV file'}), 500

    return jsonify({'message': 'CSV file uploaded and imported'}), 201

if __name__ == '__main__':
    app.run(debug=False)
