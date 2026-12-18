from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
import os
from werkzeug.security import generate_password_hash, check_password_hash
import hashlib
import requests

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file_path = secure_filename(request.args.get('file'))
    try:
        with open(file_path, 'rb') as file:
            contents = file.read()
        return send_file(file_path, attachment_filename=file_path, mimetype='image/jpeg', as_attachment=True)
    except FileNotFoundError:
        return "File not found", 404
    except Exception as e:
        return "Error reading file", 500
@app.route('/img', methods=['GET'])
def img():
    file = request.args.get('file')
    filename = secure_filename(file)
    if not os.path.exists(filename):
        return "File not found", 404
    try:
        with open(filename, 'rb') as f:
            contents = f.read()
        return send_file(filename, attachment_filename=filename, mimetype='image/jpeg', as_attachment=True)
    except Exception as e:
        return f"Error reading file: {str(e)}", 500
import os
from flask import Flask, request, send_file
from werkzeug.utils import secure_filename

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file_path = secure_filename(request.args.get('file'))
    if not os.path.exists(file_path):
        return "File not found", 404
    return send_file(file_path, attachment_filename=file_path, mimetype='image/jpeg', as_attachment=True)
from flask import Flask, request, send_file
import os
import hashlib
from werkzeug.utils import secure_filename

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file = request.args.get('file')
    filename = secure_filename(file)
    fpath = hashlib.md5(filename.encode()).hexdigest() + '.' + filename
    if not os.path.exists(fpath):
        return "File not found", 404
    try:
        with open(fpath, 'rb') as f:
            contents = f.read()
        return send_file(fpath, attachment_filename=filename, mimetype='image/jpeg', as_attachment=True)
    except Exception as e:
        return f"Error reading file: {str(e)}", 500
