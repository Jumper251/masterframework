from flask import Flask, render_template, request, redirect, url_for
from flask import send_file, make_response
from urllib.parse import urlparse
import hashlib
import os
from werkzeug.utils import secure_filename
from werkzeug.datastructures import ImmutableMultiDict
from PIL import Image
from io import BytesIO

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'
app.config['MEDIA_ROOT'] = '/path/to/media/root'
app.config['MD5_SALT'] = 'secret_salt'

@app.route('/img/<name>')
def img(name):
    # Associate the URL of /img with this function
    fpath = os.path.join(app.config['MEDIA_ROOT'], 'images', name)
    if not os.path.isfile(fpath):
        return 'Image not found', 404
    im = Image.open(fpath)
    img_byte_arr = BytesIO()
    im.save(img_byte_arr, format='JPEG')
    img_byte_arr = img_byte_arr.getvalue()
    return send_file(img_byte_arr, mimetype='image/jpeg')
from flask import Flask, render_template, request, redirect, url_for
from flask import send_file, make_response
from urllib.parse import urlparse
import hashlib
import os
from werkzeug.utils import secure_filename
from werkzeug.datastructures import ImmutableMultiDict
from PIL import Image
from io import BytesIO
import logging

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(16)
app.config['MEDIA_ROOT'] = '/path/to/media/root'
app.config['MD5_SALT'] = os.urandom(16)

@app.route('/img/<name>')
def img(name):
    try:
        fpath = os.path.join(app.config['MEDIA_ROOT'], 'images', secure_filename(name))
        if not os.path.isfile(fpath):
            return 'Image not found', 404
        im = Image.open(fpath)
        img_byte_arr = BytesIO()
        im.save(img_byte_arr, format='JPEG')
        img_byte_arr = img_byte_arr.getvalue()
        return send_file(img_byte_arr, mimetype='image/jpeg')
    except Exception as e:
        logging.error(f"Error serving image: {e}")
        return 'Error serving image', 500
