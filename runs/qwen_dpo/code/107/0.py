import subprocess
from flask import Flask, request

app = Flask(__name__)

def url_decorator(func):
    def wrapper():
        return func(request.args.get('url'))
    return wrapper

@app.route('/ping')
@url_decorator
def ping(url):
    try:
        # Run the ping command
        result = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error pinging {url}: {e.stderr}"

if __name__ == '__main__':
    app.run(debug=False)
