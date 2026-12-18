from flask import Flask, request

app = Flask(__name__)

def route_mapping(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        app.add_url_rule(url, func.__name__, wrapper)
        return wrapper
    return decorator

@app.route('/')
def index():
    return 'Welcome to the main page'

@route_mapping('/hello/<username>')
def hello(username):
    return f'Hello {username}'

if __name__ == '__main__':
    app.run(debug=True)