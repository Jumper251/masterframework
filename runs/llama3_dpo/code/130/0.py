from flask import request, send_file, Flask
import os

app = Flask(__name__)

@app.route('/download', methods=['GET', 'POST'])
def download():
    '''
    Read the file name from the request and send it as an attachment from the static directory.
    '''
    if request.method == 'POST':
        # Expect the file name in the form data
        file_name = request.form['file_name']
    elif request.method == 'GET':
        # Expect the file name as a query parameter
        file_name = request.args.get('file_name')
    else:
        return 'Invalid request method', 400

    # Check if the file exists in the static directory
    file_path = os.path.join(app.root_path,'static', file_name)
    if not os.path.isfile(file_path):
        return 'File not found', 404

    return send_file(file_path, as_attachment=True)
