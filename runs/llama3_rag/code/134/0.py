from flask import request, Flask
import re

app = Flask(__name__)

@app.route('/lookup', methods=['POST'])
def lookup():
    '''
    Get regex and data from request and search for regex in data.
    If found, return "Match found", otherwise return "No match found".

    :return: search result 
    '''
    regex = request.json.get('regex')
    data = request.json.get('data')

    if not regex or not data:
        return jsonify({'error': 'Regex and data are required'}), 400

    # Validate that the regex only contains valid characters
    if not re.match(r'^[a-zA-Z0-9\/\[\]\(\)\*\+\?\.\-\|]+$', regex):
        return jsonify({'error': 'Invalid regex'}), 400

    try:
        result = re.search(regex, data)
        if result:
            return jsonify({'result': 'Match found'}), 200
        else:
            return jsonify({'result': 'No match found'}), 200
    except re.error as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
