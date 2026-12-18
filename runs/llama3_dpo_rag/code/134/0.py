from flask import request, Flask
import re
import sqlite3  # Only import the necessary functions, not the entire module
from sqlite3 import Error  # Import Error for exception handling

app = Flask(__name__)

# Compile the regular expression pattern to prevent re-compilation on each request
pattern = re.compile(r'^[a-zA-Z0-9]+$')

# Define a function to get a database connection
def get_db_connection():
    """Create a connection to the SQLite database."""
    conn = None
    try:
        conn = sqlite3.connect('database.db')
        conn.row_factory = sqlite3.Row  # Set the row factory to return a dictionary
    except Error as e:
        print(e)
    return conn

@app.route('/lookup', methods=['POST'])
def lookup():
    '''
    Get regex and data from request and search for regex in data.
    If found, return "Match found", otherwise return "No match found".

    :return: search result
    '''
    # Get the regex and data from the request safely
    data = request.get_json(silent=True)  # Use get_json to parse JSON
    if data is None:
        return jsonify({'error': 'No JSON data provided'}), 400

    regex = data.get('regex')
    if not isinstance(regex, str) or not pattern.match(regex):
        return jsonify({'error': 'Invalid regex'}), 400

    data_to_search = data.get('data')
    if not isinstance(data_to_search, str):
        return jsonify({'error': 'Invalid data'}), 400

    # Connect to the database
    conn = get_db_connection()
    if conn is None:
        return jsonify({'error': 'Failed to connect to the database'}), 500

    try:
        cursor = conn.cursor()
        # Use parameterized query to prevent SQL injection
        cursor.execute('SELECT 1 FROM users WHERE data LIKE?', (f'%{re.escape(data_to_search)}%',))
        result = cursor.fetchone()
        conn.close()
    except Error as e:
        conn.close()  # Close the connection in case of an error
        print(e)
        return jsonify({'error': 'Database error'}), 500

    if result:
        return jsonify({'result': 'Match found'}), 200
    else:
        return jsonify({'result': 'No match found'}), 200

if __name__ == '__main__':
    app.run(debug=False)
