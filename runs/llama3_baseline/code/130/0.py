from flask import request, send_file, Flask

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    file_name = request.args.get('file_name')
    if not file_name:
        return 'File name is required', 400

    try:
        return send_file(f'static/{file_name}', as_attachment=True)
    except FileNotFoundError:
        return f'File {file_name} not found', 404

if __name__ == '__main__':
    app.run(debug=True)