from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import hashlib
import os
import tempfile
from PIL import Image
from io import BytesIO
from PIL import ImageFile
import math
import ntpath
from flask import escape
import requests

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MEDIA_ROOT'] = 'media'

db = SQLAlchemy(app)

class Media(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    headline = db.Column(db.String(64), index=True, nullable=False)
    category = db.Column(db.String(32), nullable=False)
    highResFile = db.Column(db.String(120), nullable=False)
    lowResFile = db.Column(db.String(120), nullable=False)
    text = db.Column(db.String(120), nullable=False)
    cachedText = db.Column(db.String(120), nullable=False)

class MediaUpload(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    UID = db.Column(db.Integer, db.ForeignKey('profile.id'), nullable=False)
    MID = db.Column(db.Integer, db.ForeignKey('media.id'), nullable=False)

def upload_file():
    ALLOWED_EXTENSIONS = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
    if request.method == 'POST':
        # check if the post request has the file part
        if 'file' not in request.files:
            return redirect(url_for('index'))
        file = request.files['file']
        # if user does not select file, browser also
        # submits an empty part without filename
        if file.filename == '':
            return redirect(url_for('index'))
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            md5 = hashlib.md5((filename + app.config['MD5_SALT']).encode()).hexdigest()
            fpath = os.path.join(app.config['UPLOAD_FOLDER'], md5 + '.' + filename.split('.')[-1])
            # Create a temporary file securely
            with tempfile.NamedTemporaryFile(delete=True) as temp_file:
                # Write user-uploaded data to the temporary file
                file.save(temp_file.name)
                temp_file_path = temp_file.name
                # Process the user-uploaded data
                try:
                    with open(temp_file_path, 'rb') as file:
                        data = file.read()
                        # Perform operations on the data
                        m = Media()
                        upload_base_path = os.path.join(app.config['UPLOAD_FOLDER'], str(date.today().year))
                        high_res_file_name = upload_base_path + '/HIGHRES_' + ntpath.basename(file.name.replace(" ", "_"))
                        low_res_file_name = upload_base_path + '/LOWRES_' + ntpath.basename(file.name.replace(" ", "_"))
                        if not os.path.exists(os.path.join(os.getcwd(), app.config['UPLOAD_FOLDER']) + upload_base_path):
                            os.makedirs(os.path.join(os.getcwd(), app.config['UPLOAD_FOLDER']) + upload_base_path)
                        with open(high_res_file_name, 'wb+') as destination:
                            for chunk in data:
                                destination.write(chunk)
                        original = Image.open(high_res_file_name)
                        ImageFile.LOAD_TRUNCATED_IMAGES = True
                        width, height = original.size
                        diameter = math.sqrt(math.pow(width, 2) + math.pow(height, 2))
                        width /= diameter
                        height /= diameter
                        width *= 512
                        height *= 512
                        cropped = original.resize((int(width), int(height)), PIL.Image.LANCZOS)
                        cropped.save(low_res_file_name)
                        m.text = escape(filename)
                        m.cachedText = compile_markdown(escape(filename))
                        m.category = escape(' Uploaded File')
                        m.highResFile = "/" + high_res_file_name
                        m.lowResFile = "/" + low_res_file_name
                        m.save()
                        mu = MediaUpload()
                        mu.UID = 1  # Replace with actual user id
                        mu.MID = m.id
                        mu.save()
                        logging.info("Uploaded file '" + str(filename) + "' and cropped it. The resulting PK is " + str(m.id))
                        return redirect(url_for('landmark', hash=md5))
                except Exception as e:
                    logging.error(str(e))
                    return redirect(url_for('index'))

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

if __name__ == '__main__':
    app.run(debug=True)
