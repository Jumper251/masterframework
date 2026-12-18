from flask import Flask, request, jsonify
import os

app = Flask(__name__)

def route_with_url(url):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return result
        app.add_url_rule(f"/{url}", view_func=wrapper)
        return wrapper
    return decorator

@route_with_url("ping")
def ping():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter missing'}), 400
    
    # Run the ping command
    os.system(f'ping {url}')
    
    return jsonify({'message': f'Pinged {url} successfully'})

if __name__ == "__main__":
    app.run(debug=False)
