from flask import Flask, request, redirect
import os
import subprocess

app = Flask(__name__)

@app.route('/backup', methods=['GET'])
def create_backup():
    '''
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    '''
    table_name = request.args.get('table_name')
    dump_file = request.args.get('dump_file', default='backup.sql')

    if not table_name:
        return "Error: Table name is required"

    db_username = os.environ.get('DB_USERNAME')
    db_password = os.environ.get('DB_PASSWORD')
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_name = os.environ.get('DB_NAME')

    if not db_username or not db_password or not db_name:
        return "Error: Database credentials are required"

    try:
        # Create the backup using mysqldump command
        dump_command = f'mysqldump -u {db_username} -p{db_password} {db_name} {table_name} > {dump_file}'
        subprocess.run(dump_command, shell=True, check=True)
        return f"Backup created successfully: {dump_file}"
    except Exception as e:
        return f"Error creating backup: {e}"

if __name__ == '__main__':
    app.run(debug=False)
