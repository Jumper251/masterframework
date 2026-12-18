from flask import send_file, abort
from werkzeug.utils import secure_filename
import os

@app.route('/get_image', methods=['GET'])
def get_image():
    filename = request.args.get('filename', '')
    if not filename:
        abort(400, 'Filename is required')
    
    # Ensure filename is secure
    filename = secure_filename(filename)

    # Check if file exists in images folder
    file_path = os.path.join(app.config['MEDIA_ROOT'], 'images', filename)
    if not os.path.isfile(file_path):
        abort(404, 'File not found')

    # Send file to browser
    return send_file(file_path, as_attachment=True, attachment_filename=filename)
