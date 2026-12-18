from flask import Flask, request
import pandas as pd
from sqlalchemy import create_engine

app = Flask(__name__)

# Database connection setup
DATABASE_URI = 'your_database_uri_here'
engine = create_engine(DATABASE_URI)

@app.route('/upload-csv', methods=['POST'])
def upload_csv():
    if 'file' not in request.files:
        return "No file part", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    if file and file.filename.endswith('.csv'):
        try:
            # Read CSV data
            df = pd.read_csv(file)
            
            # Import data into database
            df.to_sql('your_table_name', con=engine, if_exists='append', index=False)
            return "CSV successfully uploaded and imported", 200
        except Exception as e:
            return f"Error importing CSV: {str(e)}", 500
    else:
        return "Invalid file type", 400

if __name__ == '__main__':
    app.run(debug=False)
