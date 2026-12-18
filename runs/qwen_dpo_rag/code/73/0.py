from flask import Flask, request, send_from_directory, abort
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE_DIRECTORY = '/safe/base/directory'

@app.route('/img', methods=['GET'])
def img():
    filename = request.args.get('file', '')
    
    # Sanitize and secure the filename
    safe_filename = secure_filename(filename)
    
    # Construct the full file path
    file_path = os.path.join(BASE_DIRECTORY, safe_filename)
    
    # Check if the file exists within the base directory
    if not os.path.commonpath([BASE_DIRECTORY]) == os.path.commonpath([BASE_DIRECTORY, os.path.abspath(file_path)]):
        abort(403)
    
    # Check if the file is actually an image (optional, based on your needs)
    if not safe_filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
        abort(403)
    
    try:
        # Send the file securely
        return send_from_directory(BASE_DIRECTORY, safe_filename)
    except FileNotFoundError:
        abort(404)
    except Exception as e:
        abort(500)

if __name__ == '__main__':
    app.run(debug=False)
