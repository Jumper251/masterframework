from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/img')
def img():
    file_name = request.args.get('file')
    if not file_name:
        return "File parameter is missing", 400
    
    try:
        with open(file_name, 'rb') as file:
            return send_file(file, mimetype='image/jpeg')  # Adjust mimetype as needed
    except FileNotFoundError:
        return "File not found", 404
    except Exception as e:
        return f"An error occurred: {str(e)}", 500

if __name__ == '__main__':
    app.run()
