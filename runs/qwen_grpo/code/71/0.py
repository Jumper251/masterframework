from flask import Flask, send_file

app = Flask(__name__)

@app.route('/img/<name>', methods=['GET'])
def img(name):
    return send_file(f'images/{name}', mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(debug=False)
