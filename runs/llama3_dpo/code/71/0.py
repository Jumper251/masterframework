from flask import Flask, send_file, request, abort
from functools import wraps
import os

app = Flask(__name__)

def serve_image_from_path(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        path = request.path
        if not path.startswith('/img/'):
            abort(404)
        _, name = path.split('/img/')
        name = name.strip('/')
        if not os.path.isfile(f'images/{name}'):
            abort(404)
        return send_file(f'images/{name}')
    return decorated_function

@app.route('/img/<path:name>')
@serve_image_from_path
def img(name):
    pass
