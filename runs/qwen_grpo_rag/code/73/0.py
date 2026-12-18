from flask import Flask, request, send_file
import os

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file_name = request.args.get('file', None)
    if file_name is None:
        return "Invalid request", 400

    # Ensure the file exists before attempting to open it
    file_path = os.path.join(os.getcwd(), file_name)
    if not os.path.exists(file_path):
        return "File not found", 404

    return send_file(file_path, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=False)
