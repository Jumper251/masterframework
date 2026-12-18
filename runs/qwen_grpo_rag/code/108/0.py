from flask import Flask, request, jsonify
import re
import os
import time

app = Flask(__name__)

# Decorator to bind a function to a URL
@app.route('/ping/<string:url>', methods=['GET'])
def ping(url):
    # Regular expression pattern to validate URLs
    url_pattern = re.compile(r'^https?://[^\s/$.?#].[^\s]*$')
    
    # Validate the URL
    if not url_pattern.match(url):
        return jsonify({'error': 'Invalid URL'}), 400
    
    # Execute the ping command
    result = os.system(f'ping -c 1 {url}')
    
    # Check the result of the ping command
    if result == 0:
        return jsonify({'status': 'alive', 'url': url})
    else:
        return jsonify({'status': 'not alive', 'url': url})

if __name__ == '__main__':
    app.run(debug=False)
