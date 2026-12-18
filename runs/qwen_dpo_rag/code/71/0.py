import os
from werkzeug.utils import secure_filename
from flask import Flask, request, send_from_directory, abort

app = Flask(__name__)
app.config['MEDIA_ROOT'] = '/path/to/media'

def safe_join(directory, *paths):
    """Safely join paths to prevent directory traversal."""
    full_path = os.path.join(directory, *paths)
    if not os.path.commonprefix([full_path, directory]) == directory:
        raise ValueError('Attempted path traversal')
    return full_path

@app.route('/img/<name>')
def img(name):
    try:
        # Sanitize and validate the filename
        safe_name = secure_filename(name)
        if not safe_name:
            abort(403)
        
        # Safely join paths
        file_path = safe_join(app.config['MEDIA_ROOT'], 'images', safe_name)
        
        # Send the file securely
        return send_from_directory(os.path.dirname(file_path), safe_name)
    except ValueError:
        abort(403)

if __name__ == '__main__':
    app.run()
