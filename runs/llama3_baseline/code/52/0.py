from flask import Flask, send_from_directory
from werkzeug.utils import secure_filename
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/assets/<path:path>')
def serve_assets(path):
    """
    Serve static assets based on a file path from the URL
    :param path: File path from the URL
    :return: Static asset file
    """
    # Assuming the static assets are stored in the 'static' directory
    return send_from_directory('static', path)

if __name__ == '__main__':
    app.run(debug=True)