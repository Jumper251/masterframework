from flask import Flask, request
import os
import shutil
import datetime

app = Flask(__name__)

@app.route('/backup', methods=['GET'])
def create_backup():
    # Get the database name from query parameter
    db_name = request.args.get('db_name')
    
    if not db_name:
        return "Database name is required", 400
    
    # Define the backup directory
    backup_dir = 'backups'
    
    # Ensure the backup directory exists
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    # Generate the backup file path
    timestamp = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    backup_file_path = os.path.join(backup_dir, f'{db_name}_backup_{timestamp}.sql')
    
    # Command to run mysqldump
    command = f'mysqldump -u username -ppassword {db_name} > {backup_file_path}'
    
    # Execute the command (this is a placeholder for actual execution)
    os.system(command)
    
    return f"Backup created successfully at {backup_file_path}", 200

if __name__ == '__main__':
    app.run(debug=False)
