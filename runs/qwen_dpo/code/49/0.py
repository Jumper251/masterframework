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
    # Validate and sanitize input
    table_name = request.args.get('table')
    if not table_name or not table_name.isalnum():
        return jsonify({'error': 'Invalid table name'}), 400

    # Define the backup file path
    backup_dir = '/path/to/backup/directory'
    os.makedirs(backup_dir, exist_ok=True)
    backup_file = os.path.join(backup_dir, f'{table_name}_backup.sql')

    # Construct the mysqldump command
    command = [
        'mysqldump',
        '--user=your_username',
        '--password=your_password',
        'your_database',
        table_name,
        '>', backup_file
    ]

    try:
        # Execute the command
        subprocess.run(command, check=True, shell=True)
        return jsonify({'message': f'Backup created successfully at {backup_file}'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': 'Failed to create backup', 'details': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
