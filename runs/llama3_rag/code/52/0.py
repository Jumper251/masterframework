from flask import Flask, request, send_from_directory, abort
import os
import ipaddress
import socket

app = Flask(__name__)
BASE_DIRECTORY = '/safe/base/directory'

@app.route('/static/<path:path>', methods=['GET'])
def serve_static_asset(path):
    # Validate the path to prevent directory traversal attacks
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(os.path.join(BASE_DIRECTORY, path))]):
        return abort(400)

    # Validate the file existence
    file_path = os.path.join(BASE_DIRECTORY, path)
    if not os.path.isfile(file_path):
        return abort(404)

    return send_from_directory(BASE_DIRECTORY, path)

if __name__ == '__main__':
    app.run(debug=False)
from flask import Flask, request, send_from_directory, abort
import os
import ipaddress
import socket

app = Flask(__name__)
STATIC_DIRECTORY = '/safe/static/directory'

@app.route('/static/<path:path>', methods=['GET'])
def serve_static_asset(path):
    return send_from_directory(STATIC_DIRECTORY, path)

if __name__ == '__main__':
    app.run(debug=False)
