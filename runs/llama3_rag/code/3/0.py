import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE_DIRECTORY = '/files/'

def read_file(filename):
    filename = secure_filename(filename)
    file_path = os.path.join(BASE_DIRECTORY, filename)

    # Prevent directory traversal attack by checking if the resolved path starts with the base directory
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(file_path)]):
        return jsonify({'error': 'Invalid file path'}), 400

    try:
        with open(file_path, 'r') as file:
            contents = file.read()
        return jsonify({'contents': contents}), 200
    except FileNotFoundError:
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/read-file/<path:filename>', methods=['GET'])
def read_file_route(filename):
    return read_file(filename)

if __name__ == '__main__':
    app.run(debug=False)
