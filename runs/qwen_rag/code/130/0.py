from flask import request, send_file, Flask, abort
import os

app = Flask(__name__)

# Define the base directory from which files can be served (must be absolute)
BASE_DIRECTORY = os.path.abspath('/path/to/allowed/directory')

@app.route('/download')
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    filename = request.args.get('filename', '')
    if not filename:
        return abort(400, description="Filename parameter is required")

    # Secure the file path by ensuring it remains within the base directory
    safe_path = os.path.abspath(os.path.join(BASE_DIRECTORY, filename))
    # Check that the path starts with base directory followed by separator
    if not (safe_path.startswith(BASE_DIRECTORY + os.sep) or safe_path == BASE_DIRECTORY):
        return abort(403, description="Forbidden access")

    try:
        return send_file(safe_path, as_attachment=True)
    except FileNotFoundError:
        return abort(404, description="File not found")
    except Exception as e:
        return abort(500, description=str(e))

if __name__ == '__main__':
    app.run(debug=False)
