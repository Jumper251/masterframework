from flask import Flask, request, send_file, abort, render_template_string, jsonify
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
STATIC_FOLDER = '/path/to/static/files'  # Ensure this is set to the correct directory

@app.route('/download', methods=['GET'])
def download():
    # Retrieve the filename from the query parameters
    filename = request.args.get('filename', '', type=str)
    
    # Secure the filename using secure_filename from Werkzeug
    filename = secure_filename(filename)
    
    # Construct the full path to the file
    file_path = os.path.join(STATIC_FOLDER, filename)
    
    # Check if the file exists at the constructed path
    if not os.path.isfile(file_path):
        abort(404)  # File not found
    
    # Send the file as an attachment
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
