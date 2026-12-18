from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder=None)

@app.route('/static/<path:filename>', methods=['GET'])
def get_static_file(filename):
    return send_from_directory(os.path.join(os.getcwd(), 'static'), filename, as_attachment=False)

if __name__ == '__main__':
    app.run(debug=False)
