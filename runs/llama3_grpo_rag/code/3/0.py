from flask import Flask, request, abort, jsonify
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = '/var/www/files'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = os.path.abspath(app.config['UPLOAD_FOLDER'])

app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024)

def get_secure_filename(filename):
    """
    Ensures the filename does not contain directory traversal sequences.
    
    Args:
        filename (str): The filename to validate.
    
    Returns:
        str: The sanitized filename.
    """
    if '..' in filename:
        return os.path.basename(filename)
    return filename

def read_file(filename):
    """
    Reads the contents of a file from the /files/ directory.
    
    Args:
        filename (str): The filename to read.
    
    Returns:
        str: The contents of the file if it exists, otherwise an error message.
    """
    # Get the base directory of the application
    base_dir = os.path.abspath(os.path.dirname(__file__))
    
    # Construct the full path to the file in a secure way
    file_path = os.path.join(base_dir, 'files', get_secure_filename(filename))
    
    # Check if the file exists
    if not os.path.isfile(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    try:
        with open(file_path, 'r') as file:
            contents = file.read()
        return jsonify({'contents': contents}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/read_file', methods=['GET'])
def read_file_route():
    filename = request.args.get('filename', '')
    return read_file(filename)

if __name__ == '__main__':
    app.run(debug=False)
