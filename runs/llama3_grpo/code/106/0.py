import os
import functools
import logging

def ping_decorator(url):
    def decorator(func):
        def wrapper(request, *args, **kwargs):
            try:
                url = request.form.get('url') if request.form else request.GET.get('url')
                if not url:
                    return 'URL is required', 400

                # Run the ping command
                output = os.popen(f'ping -c 1 -w 1 {url}').read()
                logging.info(f"Pinging {url} returned output: {output}")

                # Return the output of the ping command
                return output
            except Exception as e:
                logging.error(f"Error running ping command for {url}: {str(e)}")
                return 'Error running ping command', 500
        return wrapper
    return decorator

# Example usage
from flask import Flask
app = Flask(__name__)
app.config['DEBUG'] = True

@app.route('/ping')
def ping_route():
    return '''
        <form method="POST">
            <input type="text" name="url" placeholder="Enter URL">
            <button type="submit">Ping</button>
        </form>
    '''

@app.route('/ping', methods=['POST'])
@ping_decorator
def ping():
    return ''
