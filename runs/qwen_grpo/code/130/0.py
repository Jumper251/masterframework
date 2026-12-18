from flask import request, send_file, Flask

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    filename = request.args.get('filename')
    if filename is None:
        return "Filename not provided", 400
    
    try:
        # Ensure the filename is safe to use in production
        response = send_file(filename, as_attachment=True)
        return response
    except FileNotFoundError:
        return "File not found", 404
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=False)
