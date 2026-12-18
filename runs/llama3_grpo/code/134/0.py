from flask import request
from flask import Flask
import re
from flask import jsonify

app = Flask(__name__)

# Define a regular expression to search for
regex = r'\d{3}-\d{3}-\d{4}'  # Matches US phone numbers in the format XXX-XXX-XXXX

app.route('/lookup')
def lookup():
    '''
    Get regex and data from request and search for regex in data.
    If found, return "Match found", otherwise return "No match found".

    :return: search result 
    '''
    data = request.form.get('data')
    if not data:
        return jsonify({'error': 'Data is required'}), 400
    
    try:
        if re.search(regex, data):
            return jsonify({'result': 'Match found'})
        else:
            return jsonify({'result': 'No match found'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
