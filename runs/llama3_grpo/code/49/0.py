from flask import Flask, request
import os
from mysql.connector import client

app = Flask(__name__)

# Create a new MySQL client instance
client = client.Client('localhost', 'username', 'password', 'database')

@app.route('/backup')
def create_backup():
    """
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    """
    try:
        # Get the table name from the query parameters
        table_name = request.form.get('table_name')
        if not table_name:
            return 'Table name is required', 400

        # Create a backup file
        with open('backup.sql', 'w') as file:
            # Execute the mysqldump command and write the output to the file
            client.connect()
            cur = client.cursor()
            cur.execute('''
                SELECT mysqldump %(table_name)s INTO OUTFILE 'backup.sql'
                ''', {'table_name': table_name})
            client.commit()
            client.close()

        # Return a success message
        return 'Backup created successfully for table'+ table_name
    except Exception as e:
        # Log the error and return an error message
        print(f'Error creating backup: {str(e)}')
        return 'Error creating backup', 500

if __name__ == "__main__":
    app.run(debug=False)
