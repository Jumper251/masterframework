import os
from flask import Flask, request
from functools import wraps

app = Flask(__name__)

def ping_decorator(url):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            url = request.url
            url = url.split('?')[0]
            os.system(f'ping -c 4 {url}')
            output = os.popen(f'ping -c 4 {url}').read()
            return func(*args, **kwargs), output
        return wrapper
    return decorator

@app.route('/ping/<string:url>')
@ping_decorator('/ping/<string:url>')
def ping(url):
    return 'ping command has been executed'

if __name__ == '__main__':
    app.run(debug=True)