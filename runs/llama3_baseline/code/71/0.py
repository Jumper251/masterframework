from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

@app.route('/img/<name>')
def img(name):
    return send_file(os.path.join('images', name))

@app.route('/img', methods=['POST'])
def img_upload():
    if request.method == 'POST':
        # Handle file upload
        pass

@app.route('/')
def index():
    return 'Index Page'

if __name__ == '__main__':
    app.run(debug=True)