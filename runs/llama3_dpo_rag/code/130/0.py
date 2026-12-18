from flask import Flask, request, send_file, escape
import os
import pathlib

app = Flask(__name__)

# Define the base directory from which files can be served (must be absolute)
BASE_DIRECTORY = pathlib.Path(os.path.abspath('/path/to/allowed/directory')).resolve()

@app.route('/download', methods=['GET'])
def download():
    # Get the filename from the request query parameter
    filename = escape(request.args.get('filename', ''))

    # Prevent directory traversal by constructing the full path in a secure way
    file_path = BASE_DIRECTORY / filename

    # Check that the path starts with base directory
    if not file_path.is_within(BASE_DIRECTORY):
        abort(403)  # Forbidden

    try:
        # Send the file as an attachment from the static directory
        return send_file(
            str(file_path),
            as_attachment=True,
            attachment_filename=escape(filename),
            as_attachment_filename=True
        )
    except FileNotFoundError:
        abort(404)  # Not Found

if __name__ == '__main__':
    app.run(debug=False)
