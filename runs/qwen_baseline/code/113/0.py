from flask import Flask

app = Flask(__name__)

def route(url):
    def decorator(func):
        @app.route(url)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

@route('/hello/<username>')
def hello(username):
    return f'Hello {username}'

if __name__ == '__main__':
    app.run(debug=True)
