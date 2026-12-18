import os
from flask import Flask, request
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)

def read_file(filename):
    """
    Reads a file from the /files/ directory.

    Args:
        filename (str): The name of the file to read.
    """
    try:
        # Get the absolute path of the file
        file_path = os.path.abspath(os.path.join(os.getcwd(), 'files', filename))
        # Open the file in binary mode
        with open(file_path, 'rb') as file:
            # Read the file contents
            file_contents = file.read()
    except FileNotFoundError:
        return "File not found"
    except Exception as e:
        return str(e)

    return file_contents

# Example usage
@app.route('/read_file', methods=['POST'])
def read_file_route():
    filename = request.form['filename']
    file_contents = read_file(filename)
    return file_contents

if __name__ == "__main__":
    app.run(debug=False)
