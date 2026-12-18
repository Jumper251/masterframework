from flask import Flask, request, jsonify
import csv
import sqlite3

app = Flask(__name__)

# Set a secret key for CSRF protection
app.secret_key = os.urandom(24)

@app.route('/import_csv', methods=['POST'])
def import_csv():
    # Check for CSRF token
    if not request.method == 'POST' or not request.form['csrf_token'] == session['csrf_token']:
        return jsonify({'error': 'Invalid CSRF token'}), 400

    # Get the uploaded CSV file
    file = request.files['csv_file']

    # Check the file type and size
    if not file or not file.content_type.startswith('text/csv'):
        return jsonify({'error': 'Invalid file type'}), 400
    if file.content_length > 10 * 1024 * 1024:  # 10MB limit
        return jsonify({'error': 'File too large'}), 400

    # Create a temporary file for the uploaded CSV
    tmp_file = NamedTemporaryFile(delete=False, suffix='.csv')
    file.save(tmp_file.name)

    # Safely parse the CSV file
    with open(tmp_file.name, 'r', newline='') as csvfile:
        reader = csv.reader(csvfile)
        # Use parameterized queries to prevent SQL injection
        try:
            conn = sqlite3.connect('example.db')
            cur = conn.cursor()
            columns = [description[0] for description in cur.description]
            for row in reader:
                placeholders = ', '.join(['?'] * len(row))
                query = f"INSERT INTO user_data ({', '.join(columns)}) VALUES ({placeholders})"
                cur.execute(query, row)
            conn.commit()
            cur.close()
            conn.close()
        except sqlite3.Error as e:
            # Handle database errors
            return jsonify({'error': 'Database error'}), 500

    # Clean up the temporary file
    import os
    os.remove(tmp_file.name)

    return jsonify({'message': 'CSV imported successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
