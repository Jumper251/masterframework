from flask import Flask, request, redirect, url_for, render_template_string
import sqlite3

app = Flask(__name__)

# Function to create a SQLite database and table
def init_db():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS csv_data (id INTEGER PRIMARY KEY, data TEXT)''')
    conn.commit()
    conn.close()

# Route to handle file uploads
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return 'No file part', 400
    file = request.files['file']
    if file.filename == '':
        return 'No selected file', 400
    if file and file.filename.endswith('.csv'):
        conn = sqlite3.connect('data.db')
        c = conn.cursor()
        # Assuming each row in the CSV is a single entry in the database
        for line in file.stream:
            c.execute("INSERT INTO csv_data (data) VALUES (?)", (line.decode(),))
        conn.commit()
        conn.close()
        return 'File uploaded successfully', 200
    else:
        return 'Invalid file type', 400

if __name__ == '__main__':
    init_db()
    app.run(debug=False)
