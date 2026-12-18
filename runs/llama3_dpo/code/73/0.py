from flask import request, send_file

@app.route('/img')
def img():
    file_path = request.args.get('file')
    if file_path is not None:
        try:
            with open(file_path, 'rb') as f:
                return send_file(f, as_attachment=True, attachment_filename=os.path.basename(file_path))
        except Exception as e:
            # Handle the exception, for example:
            return {'error': str(e)}, 400
    else:
        # File parameter is missing
        return {'error': 'File parameter is missing'}, 400
