from flask import Flask, request, jsonify
import os
import subprocess

app = Flask(__name__)

@app.route('/backup')
def create_backup():
    '''
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    '''
    table_name = request.args.get('table', '')
    
    # Validate the table name to prevent command injection
    if not re.match(r'^[A-Za-z0-9_]+$', table_name):
        return jsonify({'error': 'Invalid table name'}), 400

    # Define the backup file path
    backup_file_path = f'/path/to/backups/{table_name}_backup.sql'
    
    # Construct the mysqldump command
    command = [
        'mysqldump',
        '-u', os.environ.get('DB_USER'),
        '-p' + os.environ.get('DB_PASSWORD'),
        os.environ.get('DB_NAME', 'db'),
        table_name,
        '-r', backup_file_path
    ]
    
    try:
        # Execute the mysqldump command
        subprocess.run(command, check=True)
        return jsonify({'message': f'Backup created successfully at {backup_file_path}'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Failed to create backup: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=False)
