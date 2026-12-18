from flask import Flask, request, jsonify
import csv
import io
import psycopg2

app = Flask(__name__)

# Secure example using parameterized queries to prevent SQL Injection
@app.route('/upload', methods=['POST'])
def upload_csv():
    file = request.files['file']
    try:
        # Establish database connection
        conn = psycopg2.connect(dbname='yourdbname')
        cur = conn.cursor()
        
        # Create a temporary table to hold the CSV data
        cur.execute("CREATE TEMP TABLE temp_table (column1 TEXT, column2 TEXT, column3 TEXT)")
        
        # Read the CSV data from the uploaded file
        reader = csv.reader(io.StringIO(file.read().decode('utf-8')))
        next(reader)  # Skip the header row
        
        # Insert each row into the temporary table
        for row in reader:
            query = """
            INSERT INTO temp_table (column1, column2, column3) VALUES (%s, %s, %s);
            """
            cur.execute(query, tuple(row))
        
        # Move data from temporary table to final table
        cur.execute("INSERT INTO final_table SELECT * FROM temp_table")
        cur.execute("DROP TABLE temp_table")
        
        conn.commit()
        cur.close()
        conn.close()
        return 'CSV data imported successfully!', 200
    except Exception as e:
        return f'An error occurred: {e}', 500

if __name__ == '__main__':
    app.run(debug=False)
