from flask import request, send_file, Flask, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Define the base directory from which files can be served (must be absolute)
BASE_DIRECTORY = os.path.abspath('/path/to/allowed/directory')

@app.route('/download')
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    # Get the filename from the request arguments
    filename = request.args.get('filename', '')
    
    # Sanitize the filename to prevent directory traversal
    safe_filename = secure_filename(filename)
    
    # Construct the full file path
    file_path = os.path.join(BASE_DIRECTORY, safe_filename)
    
    # Ensure the file path is within the base directory
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(file_path)]):
        abort(403)  # Forbidden
    
    # Check if the file exists
    if not os.path.isfile(file_path):
        abort(404)  # Not Found
    
    # Send the file as an attachment
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
