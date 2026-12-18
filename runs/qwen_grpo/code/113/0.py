from flask import Flask, request

app = Flask(__name__)

def url_mapping(url):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(request.args.get('username'))
        app.add_url_rule(url, func.__name__, wrapper)
        return wrapper
    return decorator

@url_mapping('/hello/')
def hello(username):
    return f'Hello {username}'

if __name__ == '__main__':
    app.run(debug=False)
