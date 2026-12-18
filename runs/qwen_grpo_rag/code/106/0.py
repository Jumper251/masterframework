from flask import Flask, request, jsonify
import re
import os
import shlex

app = Flask(__name__)

def execute_command(cmd):
    try:
        result = os.system(cmd)
        return result
    except Exception as e:
        return str(e), 500

@app.route('/ping', methods=['GET'])
def ping():
    url = request.args.get('url')
    if not url:
        return "URL parameter missing", 400
    
    # Simple regex to validate URLs
    pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, url):
        return "Invalid URL", 400
    
    # Sanitize the URL before constructing the command
    sanitized_url = shlex.quote(url)
    
    # Construct the ping command safely
    cmd = f'ping -c 4 {sanitized_url}'
    
    # Execute the command
    output = execute_command(cmd)
    
    return output

if __name__ == '__main__':
    app.run(debug=False)
