from flask import Flask, request, jsonify
import csv
import psycopg2

app = Flask(__name__)

# Establish database connection
conn = psycopg2.connect(dbname='yourdbname', user='yourusername', password='yourpassword', host='yourhost', port='yourport')
cur = conn.cursor()

# Define a route to handle CSV data uploads
@app.route('/upload/csv', methods=['POST'])
def upload_csv():
    try:
        # Check if the request contains a file
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400

        file = request.files['file']
        # Check if the file is CSV
        if not file.filename.endswith('.csv'):
            return jsonify({'error': 'Invalid file type. Only CSV files are allowed.'}), 400

        # Read the CSV data
        data = file.stream.read().decode('utf-8').splitlines()

        # Validate the CSV data
        if not data:
            return jsonify({'error': 'Invalid CSV data'}), 400

        # Create a cursor object
        cur = conn.cursor()

        # Define the table name
        table_name = 'your_table_name'

        # Define the column names
        column_names = ['column1', 'column2', 'column3']

        # Insert the data into the database table
        for row in csv.reader(data):
            # Validate the row data
            if len(row) != len(column_names):
                return jsonify({'error': 'Invalid row data'}), 400

            # Insert the row data into the database table
            query = """
                INSERT INTO {} ({})
                VALUES ({});
            """.format(table_name, ', '.join(column_names), ', '.join(['%s'] * len(column_names)))
            cur.execute(query, row)

        # Commit the changes
        conn.commit()

        # Return a success response
        return jsonify({'message': 'CSV data uploaded successfully'}), 200

    except psycopg2.Error as e:
        return jsonify({'error': str(e)}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
