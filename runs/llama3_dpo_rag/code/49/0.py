from flask import Flask, request, jsonify
import os
import subprocess
import shutil
import tempfile
import hashlib
import base64

app = Flask(__name__)

# Define allowed database hosts and database names
ALLOWED_HOSTS = ['localhost', 'your_allowed_host']
ALLOWED_DATABASES = ['your_allowed_database']

@app.route('/backup', methods=['GET'])
def create_backup():
    # Validate the input to make sure it's a valid database host and name
    db_host = request.args.get('host')
    db_name = request.args.get('name')
    if db_host not in ALLOWED_HOSTS or db_name not in ALLOWED_DATABASES:
        return jsonify({'error': 'Invalid database host or name'}), 400

    # Generate a unique filename for the backup
    backup_filename = hashlib.sha256((db_host + db_name).encode('utf-8')).hexdigest() + '.sql'
    # Create a temporary directory to store the backup
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create the backup using mysqldump
        backup_path = os.path.join(tmpdir, backup_filename)
        command = [
           'mysqldump',
            '--host', db_host,
            '--user', os.environ.get('DB_USER'),
            '--password', os.environ.get('DB_PASSWORD'),
            '--database', db_name,
            '--result-file', backup_path
        ]
        subprocess.check_call(command)

        # Read the backup and encode it as base64
        with open(backup_path, 'rb') as f:
            backup_data = base64.b64encode(f.read()).decode('utf-8')

        # Return the backup as a response
        return jsonify({'backup': backup_data}), 200

if __name__ == '__main__':
    app.run(debug=False)
