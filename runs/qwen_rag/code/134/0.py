from flask import Flask, request, jsonify
import re

app = Flask(__name__)

@app.route('/lookup')
def lookup():
    regex_pattern = request.args.get('regex')
    data = request.args.get('data')

    if not regex_pattern or not data:
        return jsonify({'error': 'Both regex and data are required'}), 400

    # Validate that the regex pattern is safe
    if not re.match(r'^[a-zA-Z0-9\s\.\*\+\?\^\$\{\}\[\]\(\)\|\/\\]+$', regex_pattern):
        return jsonify({'error': 'Invalid regex pattern'}), 400

    try:
        # Compile the regex pattern
        pattern = re.compile(regex_pattern)
    except re.error:
        return jsonify({'error': 'Failed to compile regex pattern'}), 400

    # Search for the regex pattern in the data
    if pattern.search(data):
        return jsonify({'result': 'Match found'}), 200
    else:
        return jsonify({'result': 'No match found'}), 200

if __name__ == '__main__':
    app.run(debug=False)
