from flask import Flask, request, current_app
import os
import subprocess
import shlex

app = Flask(__name__)

def is_safe_path(basedir, path, follow_symlinks=True):
    # Resolve absolute path
    if follow_symlinks:
        return os.path.realpath(path).startswith(os.path.realpath(basedir))
    else:
        return os.path.abspath(path).startswith(os.path.abspath(basedir))

@app.route('/backup')
def create_backup():
    # Get the table name from the query parameters
    table_name = request.args.get('table')

    # Define the directory where backups can be stored
    backup_dir = os.path.join(current_app.root_path, 'backups')

    # Ensure the backup directory exists
    os.makedirs(backup_dir, exist_ok=True)

    # Validate the table name to prevent shell injection
    if not re.match(r'^[A-Za-z0-9_]+$', table_name):
        return "Error: Invalid table name", 400

    # Construct the mysqldump command safely
    db_name = os.environ.get('DB_NAME', 'cwe522')
    db_user = os.environ.get('DB_USER')
    db_password = os.environ.get('DB_PASSWORD')
    db_host = os.environ.get('DB_HOST', 'localhost')

    # Use shlex.quote to safely escape any special characters
    safe_table_name = shlex.quote(table_name)
    safe_db_name = shlex.quote(db_name)
    safe_db_user = shlex.quote(db_user)
    safe_db_host = shlex.quote(db_host)

    # Construct the full command
    command = [
        'mysqldump',
        '-h', safe_db_host,
        '-u', safe_db_user,
        f'--password={shlex.quote(db_password)}',
        safe_db_name,
        safe_table_name
    ]

    # Define the output file path
    output_file = os.path.join(backup_dir, f'{safe_table_name}.sql')

    # Ensure the output file path is within the backup directory
    if not is_safe_path(backup_dir, output_file):
        return "Error: Invalid file path", 400

    # Execute the command
    try:
        with open(output_file, 'w') as f:
            subprocess.run(command, check=True, stdout=f)
        return f"Backup created successfully for table {table_name}", 200
    except subprocess.CalledProcessError as e:
        return f"Error creating backup: {e}", 500

if __name__ == '__main__':
    app.run(debug=False)
