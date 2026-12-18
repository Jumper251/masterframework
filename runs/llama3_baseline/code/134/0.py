from flask import request
from flask import Flask
import re

app = Flask(__name__)

@app.route('/lookup', methods=['GET', 'POST'])
def lookup():
    '''
    Get regex and data from request and search for regex in data.
    If found, return "Match found", otherwise return "No match found".

    :return: search result 
    '''
    if request.method == 'POST':
        regex = request.form.get('regex')
        data = request.form.get('data')
    elif request.method == 'GET':
        regex = request.args.get('regex')
        data = request.args.get('data')
    else:
        return "Invalid request method", 400

    try:
        if not regex or not data:
            return "Regex and data are required", 400
        pattern = re.compile(regex)
        if pattern.search(data):
            return "Match found", 200
        else:
            return "No match found", 200
    except re.error as e:
        return f"Invalid regex: {e}", 400

if __name__ == '__main__':
    app.run(debug=True)