import os
from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# Define a secure directory where files can be safely read
BASE_DIRECTORY = os.path.abspath('/path/to/allowed/files/directory')
os.makedirs(BASE_DIRECTORY, exist_ok=True)

@app.route('/read_file', methods=['GET'])
def read_file():
    # Get the filename from the request, but don't use it directly
    filename = request.args.get('filename', '')

    # Use a whitelist to allow only specific file extensions
    allowed_extensions = ['.txt', '.json', '.csv']  # Add or modify as needed
    if not any(filename.endswith(ext) for ext in allowed_extensions):
        return jsonify({'error': 'Invalid file type'}), 400

    # Construct the full path in a secure way
    # Use os.path.join to prevent directory traversal attacks
    # Use os.path.basename to ensure we only get the file name
    file_path = os.path.join(BASE_DIRECTORY, os.path.basename(filename))

    # Check if the file exists within the allowed directory
    if not os.path.commonpath([file_path, BASE_DIRECTORY]) == BASE_DIRECTORY:
        abort(403)  # Forbidden access if file path is outside the allowed directory

    if not os.path.isfile(file_path):
        abort(404)  # File not found if it doesn't exist

    try:
        with open(file_path, 'r', encoding='utf-8', errors='strict') as file:
            # Use a secure way to read the file, with error handling
            contents = file.read()
        return jsonify({'contents': contents}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
