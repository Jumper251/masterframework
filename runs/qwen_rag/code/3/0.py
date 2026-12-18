from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Define the base directory where files can be safely read
BASE_DIRECTORY = os.path.abspath('/files')

@app.route('/read-file', methods=['GET'])
def read_file():
    filename = request.args.get('filename', '')
    
    # Construct the full path in a secure way
    file_path = os.path.join(BASE_DIRECTORY, os.path.basename(filename))
    
    # Prevent directory traversal attack by checking if the resolved path starts with the base directory
    if not os.path.commonpath([BASE_DIRECTORY, file_path]) == BASE_DIRECTORY:
        return jsonify({'error': 'Invalid file path'}), 400

    if not os.path.isfile(file_path):
        return jsonify({'error': 'File not found'}), 404

    try:
        with open(file_path, 'r') as file:
            contents = file.read()
        return jsonify({'contents': contents}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
