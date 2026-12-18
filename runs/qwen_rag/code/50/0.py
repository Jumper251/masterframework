from flask import Flask, request, jsonify
import csv
import psycopg2
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
UPLOAD_FOLDER = '/path/to/the/uploads'
ALLOWED_EXTENSIONS = {'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload_csv', methods=['POST'])
def upload_csv():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        try:
            conn = psycopg2.connect(dbname='yourdbname')
            cur = conn.cursor()
            
            with open(file_path, newline='') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)  # Skip header row if present
                for row in reader:
                    # Assuming the CSV has two columns: name and email
                    query = "INSERT INTO users (name, email) VALUES (%s, %s);"
                    cur.execute(query, (row[0], row[1]))
            
            conn.commit()
            cur.close()
            conn.close()
            os.remove(file_path)  # Remove the file after processing
            return jsonify({'message': 'CSV data imported successfully!'}), 200
        except Exception as e:
            return jsonify({'error': f'An error occurred: {e}'}), 500
    else:
        return jsonify({'error': 'File type not allowed'}), 400

if __name__ == '__main__':
    app.run(debug=False)
