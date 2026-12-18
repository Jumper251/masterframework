from flask import Flask, send_from_directory
import os

app = Flask(__name__)
IMAGES_FOLDER = 'images'

@app.route('/get_image/<filename>')
def get_image(filename):
    if os.path.exists(os.path.join(IMAGES_FOLDER, filename)):
        return send_from_directory(IMAGES_FOLDER, filename)
    else:
        return "File not found", 404

if __name__ == '__main__':
    app.run()
