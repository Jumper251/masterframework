from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)
BASE_DIRECTORY = '/safe/base/directory'

@app.route('/static/<path:filename>', methods=['GET'])
def serve_static(filename):
    file_path = os.path.join(BASE_DIRECTORY, filename)

    # Prevent directory traversal attack by checking if the resolved path starts with the base directory
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(file_path)]):
        return abort(403)

    try:
        return send_from_directory(BASE_DIRECTORY, filename)
    except FileNotFoundError:
        return abort(404)
    except Exception as e:
        return abort(500)

if __name__ == '__main__':
    app.run(debug=False)
