from flask import Flask, request, send_file
import os
import subprocess
import shutil
from io import BytesIO

app = Flask(__name__)

@app.route('/backup')
def create_backup():
    '''
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    '''
    # Get the database credentials and table name from the query parameters
    db_user = request.args.get('db_user')
    db_password = request.args.get('db_password')
    db_host = request.args.get('db_host')
    db_name = request.args.get('db_name')
    table_name = request.args.get('table_name')

    # Check if all parameters are provided
    if not all([db_user, db_password, db_host, db_name, table_name]):
        return {'error': 'Missing required parameters'}, 400

    # Construct the mysqldump command
    command = [
       'mysqldump',
        '-u', db_user,
        '-p' + db_password,
        '-h', db_host,
        db_name,
        table_name
    ]

    try:
        # Run the mysqldump command and capture the output
        output = subprocess.check_output(command).decode('utf-8')
    except subprocess.CalledProcessError as e:
        return {'error': 'Failed to create backup'}, 500

    # Create a temporary file to store the backup
    tmp_file = BytesIO()
    tmp_file.write(output.encode('utf-8'))

    # Return the backup as a downloadable file
    return send_file(
        tmp_file,
        as_attachment=True,
        attachment_filename=f'{table_name}.sql',
        mimetype='text/plain'
    )
