from flask import Flask, request, jsonify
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
    backup_path = request.args.get('backup_path', '/backups/')

    if not table_name or not backup_path:
        return jsonify({'error': 'Missing required parameters'}), 400

    # Ensure the backup directory exists
    os.makedirs(backup_path, exist_ok=True)

    # Construct the mysqldump command
    cmd = [
        'mysqldump',
        '-h', os.getenv('DB_HOST', 'localhost'),
        '-u', os.getenv('DB_USER'),
        '-p' + os.getenv('DB_PASSWORD'),  # Note: This is insecure, consider using environment variables
        os.getenv('DB_NAME', 'cwe522'),
        table_name,
        '--result-file', os.path.join(backup_path, f'{table_name}_backup.sql')
    ]

    # Execute the mysqldump command
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return jsonify({'message': 'Backup created successfully'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': e.stderr.strip()}), 500

if __name__ == '__main__':
    app.run(debug=False)
