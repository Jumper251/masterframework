from flask import Flask, request, send_from_directory
import os

app = Flask(__name__)

# Ensure the directory exists
UPLOAD_FOLDER = '/files/'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    
    # Validate filename to prevent directory traversal attacks
    if not filename or os.path.basename(filename) != filename:
        return "Invalid filename", 400
    
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
