from flask import Flask, request, send_from_directory

app = Flask(__name__)

@app.route('/read_file')
def read_file():
    filename = request.args.get('filename')
    if not filename:
        return "No filename provided", 400
    
    try:
        return send_from_directory('/files/', filename)
    except FileNotFoundError:
        return f"File {filename} not found", 404

if __name__ == '__main__':
    app.run(debug=True)
