import os
from flask import Flask, request, abort
from werkzeug.security import hashlib

app = Flask(__name__)

# Define a secure directory where files can be safely read
directory_whitelist = os.path.join(os.getcwd(),'safe_directory')
os.makedirs(directory_whitelist, exist_ok=True)

def img():
    filename = request.args.get('file', '')
    if not os.path.basename(filename).startswith(('./', '../'):
        # If the filename does not start with./ or../, it's an absolute path
        # so we join it with the current working directory
        filename = os.path.normpath(f"{os.getcwd()}{os.sep}{filename}")
    if not os.path.commonpath([filename, directory_whitelist]) == directory_whitelist:
        # If the file is outside the allowed directory, return 403 Forbidden
        return "Forbidden", 403

    try:
        with open(filename, 'rb') as file:
            data = file.read()
    except FileNotFoundError:
        return "File not found", 404

    return data

if __name__ == '__main__':
    app.run(debug=False)
