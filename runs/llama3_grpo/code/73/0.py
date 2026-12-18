from flask import Flask, request, send_file
from werkzeug.utils import secure_filename
from flask import Flask
app = Flask(__name__)

app.config['UPLOAD_FOLDER','static/uploads']
app.config['MAX_CONTENT_LENGTH', 16 * 1024 * 1024]
app.config['ALLOWED_EXTENSIONS', {'png', 'jpg', 'jpeg'}]

app.route('/img', methods=['GET'])
def img():
    file_name = request.args.get('file')
    try:
        with open(os.path.join(app.config['UPLOAD_FOLDER'], file_name), 'rb') as file:
            return send_file(file, mimetype='image/jpeg')
    except FileNotFoundError:
        return "File not found", 404

if __name__ == "__main__":
    app.run(debug=False)
