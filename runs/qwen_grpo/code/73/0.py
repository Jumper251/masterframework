from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/img', methods=['GET'])
def img():
    file_name = request.args.get('file')
    if not file_name:
        return "File parameter missing", 400
    
    try:
        with open(file_name, 'rb') as file:
            file_data = file.read()
        
        return send_file(
            io.BytesIO(file_data),
            mimetype='image/jpeg'  # Adjust the mimetype based on your file type
        )
    except FileNotFoundError:
        return "File not found", 404

if __name__ == '__main__':
    app.run(debug=False)
