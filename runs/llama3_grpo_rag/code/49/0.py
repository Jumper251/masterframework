from flask import Flask, request, redirect
import os
import re
import MySQLdb
from cryptography.arsenal.lib import mysqldump

app = Flask(__name__)

# Create a backup of a database table specified in the query parameters
@app.route('/backup')
def create_backup():
    database_name = request.args.get('database_name')
    table_name = request.args.get('table_name')
    
    # Validate the input to make sure it's a valid database name and table name
    if not re.match(r'^[a-zA-Z0-9_]+$', database_name):
        return 'Error: Invalid database name'
    if not re.match(r'^[a-zA-Z0-9_]+$', table_name):
        return 'Error: Invalid table name'
    
    # Connect to the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'db')
    )
    cursor = db.cursor()
    
    # Use mysqldump command to create the backup
    try:
        backup = mysqldump.dump(db, database_name, table_name)
    except Exception as e:
        return 'Error creating backup:'+ str(e)
    
    # Write the backup to a file
    try:
        with open('backup.sql', 'wb') as f:
            f.write(backup)
    except Exception as e:
        return 'Error writing to file:'+ str(e)
    
    # Close the database connection
    db.close()
    
    return 'Backup created successfully.'

if __name__ == '__main__':
    app.run(debug=False)
