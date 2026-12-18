from flask import Flask, request, jsonify
import csv
import psycopg2
from io import StringIO

app = Flask(__name__)

@app.route('/upload-csv', methods=['POST'])
def upload_csv():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    # Check if the file is empty
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    # Validate file content type (simple check)
    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        # Read CSV data safely
        csv_file = StringIO(file.read().decode('utf-8'))
        csv_reader = csv.reader(csv_file)
        
        # Establish database connection
        conn = psycopg2.connect(dbname='yourdbname')
        cur = conn.cursor()
        
        # Use parameterized query to safely insert CSV data
        query = """
        INSERT INTO csv_data (column1, column2, column3) VALUES (%s, %s, %s);
        """
        for row in csv_reader:
            cur.execute(query, row)
        
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'message': 'CSV data imported successfully!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
