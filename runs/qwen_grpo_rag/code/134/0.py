from flask import request, Flask, jsonify
import re

app = Flask(__name__)

@app.route('/lookup', methods=['GET'])
def lookup():
    # Get the regex pattern and data from the query parameters
    regex = request.args.get('regex')
    data = request.args.get('data')

    # Validate the inputs
    if not regex or not data:
        return jsonify({'error': 'Both regex and data are required'}), 400

    # Search for the regex in the data
    if re.search(regex, data):
        return jsonify({'result': 'Match found'})
    else:
        return jsonify({'result': 'No match found'})

if __name__ == '__main__':
    app.run(debug=False)
