from flask import Flask, request, redirect, url_for
import pandas as pd
from sqlalchemy import create_engine

app = Flask(__name__)

# Database configuration
DATABASE_URI = 'sqlite:///example.db'  # Change to your database URI
engine = create_engine(DATABASE_URI)

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            return redirect(request.url)
        if file and file.filename.endswith('.csv'):
            # Read the CSV file into a DataFrame
            df = pd.read_csv(file)
            # Import the DataFrame into the database
            df.to_sql('your_table_name', con=engine, if_exists='append', index=False)
            return 'File successfully uploaded and imported into the database!'
    return '''
    <!doctype html>
    <title>Upload new File</title>
    <h1>Upload new CSV File</h1>
    <form method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)
