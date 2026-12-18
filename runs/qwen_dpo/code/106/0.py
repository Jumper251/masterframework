import subprocess
from flask import Flask, request

app = Flask(__name__)

def route(url_rule):
    def decorator(f):
        @app.route(url_rule)
        def wrapper(*args, **kwargs):
            return f(*args, **kwargs)
        return wrapper
    return decorator

@route('/ping')
def ping():
    url = request.args.get('url')
    if not url:
        return "URL parameter is missing", 400
    
    try:
        output = subprocess.check_output(['ping', '-c', '4', url], stderr=subprocess.STDOUT, text=True)
        return output
    except subprocess.CalledProcessError as e:
        return f"Error pinging {url}: {e.output}", 500

if __name__ == '__main__':
    app.run(debug=False)
