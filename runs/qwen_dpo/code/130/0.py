from flask import request, send_from_directory, Flask

app = Flask(__name__)

@app.route('/download')
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    # Ensure the filename is safe to prevent directory traversal attacks
    from werkzeug.utils import secure_filename
    filename = secure_filename(request.args.get('filename', ''))
    
    if not filename:
        return "No filename provided", 400
    
    # Send the file from the static directory
    return send_from_directory('static', filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
