from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    if not filename:
        return "Filename is required", 400
    
    # Construct the full path to the file
    file_path = f"/files/{filename}"
    
    try:
        # Check if the file exists
        return send_file(file_path, as_attachment=True)
    except FileNotFoundError:
        return "File not found", 404

if __name__ == '__main__':
    app.run(debug=False)
