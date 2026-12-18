from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file_path = request.args.get('file')
    if file_path:
        try:
            with open(file_path, 'rb') as file:
                return send_file(file, mimetype='application/octet-stream')
        except FileNotFoundError:
            return 'File not found', 404
    else:
        return 'File parameter missing', 400

if __name__ == '__main__':
    app.run(debug=True)