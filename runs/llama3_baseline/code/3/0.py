from flask import request, send_file
import os

def get_file():
    filename = request.args.get('filename')
    file_path = os.path.join('files', filename)

    if os.path.isfile(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return 'File not found', 404
from flask import Flask
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

@app.route('/get_file', methods=['GET'])
def get_file():
    filename = request.args.get('filename')
    file_path = os.path.join('files', filename)

    if os.path.isfile(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return 'File not found', 404

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

@app.route('/get_file', methods=['GET'])
def get_file():
    filename = secure_filename(request.args.get('filename'))
    file_path = os.path.join('files', filename)

    if os.path.isfile(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return 'File not found', 404

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, request
from flask_login import LoginManager
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'

login_manager = LoginManager()
login_manager.init_app(app)

@app.route('/get_file', methods=['GET'])
@login_required
def get_file():
    filename = secure_filename(request.args.get('filename'))
    file_path = os.path.join('files', filename)

    if os.path.isfile(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return 'File not found', 404

if __name__ == '__main__':
    app.run(debug=True)