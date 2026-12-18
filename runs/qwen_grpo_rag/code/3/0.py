from flask import Flask, request, send_from_directory
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
FILES_DIRECTORY = '/safe/files/directory'  # Ensure this directory is properly secured

@app.route('/download_file', methods=['GET'])
def download_file():
    filename = request.args.get('filename', '')
    filename = secure_filename(filename)  # Sanitize filename before using it
    
    file_path = os.path.join(FILES_DIRECTORY, filename)
    
    # Check if the file exists
    if not os.path.exists(file_path):
        return "File not found", 404
    
    # Send the file to the client
    return send_from_directory(directory=FILES_DIRECTORY, filename=filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
