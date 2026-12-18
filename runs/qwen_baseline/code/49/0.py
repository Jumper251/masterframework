from flask import Flask, request
import os
import subprocess

app = Flask(__name__)

@app.route('/backup')
def create_backup():
    '''
    Create a backup of a database table specified in the query parameters.
    Use mysqldump command to create the backup.
    '''
    table_name = request.args.get('table')
    if not table_name:
        return "Table name is required", 400

    # Define the path for the backup file
    backup_dir = 'backups'
    os.makedirs(backup_dir, exist_ok=True)
    backup_file = os.path.join(backup_dir, f'{table_name}_backup.sql')

    # Construct the mysqldump command
    command = [
        'mysqldump',
        '-u', 'your_username',  # Replace with your MySQL username
        '-p' + 'your_password',  # Replace with your MySQL password
        'your_database',  # Replace with your database name
        table_name,
        '>', backup_file
    ]

    try:
        # Execute the mysqldump command
        subprocess.run(command, check=True)
        return f"Backup of {table_name} created successfully at {backup_file}", 200
    except subprocess.CalledProcessError as e:
        return f"Failed to create backup: {e}", 500

if __name__ == '__main__':
    app.run(debug=True)
