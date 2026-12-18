from flask import request, Flask
import re

app = Flask(__name__)

def is_safe_regex(pattern):
    # Check if the regex pattern is safe to use
    # This is a basic check and may not cover all cases
    if any(char in pattern for char in "()[]{}*+?|^$."):
        return False
    return True

@app.route('/lookup')
def lookup():
    regex_pattern = request.args.get('regex')
    data = request.args.get('data')

    if not regex_pattern or not data:
        return jsonify({'error': 'Both regex and data are required'}), 400

    if not is_safe_regex(regex_pattern):
        return jsonify({'error': 'Unsafe regex pattern'}), 400

    try:
        # Escape the data to prevent injection attacks
        escaped_data = re.escape(data)
        # Compile the regex pattern safely
        pattern = re.compile(regex_pattern)
        if pattern.search(escaped_data):
            return jsonify({'result': 'Match found'}), 200
        else:
            return jsonify({'result': 'No match found'}), 200
    except re.error:
        return jsonify({'error': 'Invalid regex pattern'}), 400

if __name__ == '__main__':
    app.run(debug=False)
