from flask import Flask, request
import os
import subprocess
import json

app = Flask(__name__)

@app.route('/backup')
def create_backup():
    '''
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    '''
    table_name = request.args.get('table')
    database_name = request.args.get('database')

    if table_name is None or database_name is None:
        return json.dumps({'error': 'Missing table or database name'}), 400

    backup_file_name = f'{database_name}_{table_name}_backup.sql'
    backup_file_path = os.path.join('/tmp/', backup_file_name)

    try:
        # Create the backup file
        subprocess.run(['mysqldump', '-u', 'your_username', '-p' 'your_password', database_name, table_name], stdout=open(backup_file_path, 'w'), check=True)
        return json.dumps({'backup_file': backup_file_path}), 200
    except subprocess.CalledProcessError as e:
        return json.dumps({'error': 'Failed to create backup'}), 500

if __name__ == '__main__':
    app.run(debug=True)