from flask import request, send_file, Flask, redirect_url

app = Flask(__name__)

# Define the base directory from which files can be served (must be absolute)
BASE_DIRECTORY = os.path.abspath('/path/to/allowed/directory')

@app.route('/download')
def download():
    filename = request.form.get('filename', '')
    if not filename:
        return redirect(redirect_url('index'))

    # Secure the file path by ensuring it remains within the base directory
    safe_path = os.path.abspath(os.path.join(BASE_DIRECTORY, filename))
    # Check that the path starts with base directory followed by separator
    if not (safe_path.startswith(BASE_DIRECTORY + os.sep) or safe_path == BASE_DIRECTORY):
        return abort(403)  # Forbidden

    try:
        return send_file(safe_path, as_attachment=True, attachment_filename=filename)
    except FileNotFoundError:
        return abort(404)  # Not Found

if __name__ == '__main__':
    app.run(debug=False)
