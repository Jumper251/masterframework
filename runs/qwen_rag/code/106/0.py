from flask import Flask, request, jsonify
import subprocess
import re

app = Flask(__name__)

def validate_ip(ip):
    pattern = re.compile(r"^(\d{1,3}\.){3}\d{1,3}$")
    if pattern.match(ip):
        parts = ip.split(".")
        return all(0 <= int(part) <= 255 for part in parts)
    return False

@app.route('/ping', methods=['GET'])
def ping():
    url = request.args.get('ip')
    
    if not validate_ip(url):
        return jsonify({'error': 'Invalid IP address'}), 400

    try:
        output = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=True)
        return jsonify({'output': output.stdout}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': e.stderr}), 500

if __name__ == '__main__':
    app.run(debug=False)
