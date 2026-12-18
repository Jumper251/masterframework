from flask import request, send_file, Flask
from werkzeug.utils import secure_filename
from io import BytesIO

app = Flask(__name__)

# Define allowed extensions for download
ALLOWED_EXTENSIONS = ['pdf', 'txt', 'docx', 'xlsx', 'png', 'jpg', 'jpeg', 'gif']

def allowed_file(filename):
    """Check if a file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/download')
def download():
    """
    Read the file name from the request and send it as an attachment from the static directory.
    """
    file_name = request.form.get('file_name')
    if not file_name:
        return "File name is missing", 400

    if not allowed_file(file_name):
        return "Invalid file type", 400

    try:
        # Open the file from the static directory
        with open('static/' + file_name, 'rb') as file:
            # Send the file as an attachment
            return send_file(file, mimetype='application/octet-stream', attachment_filename=file_name)
    except FileNotFoundError:
        return "File not found", 404

if __name__ == "__main__":
    app.run(debug=False)
