from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import threading
from functools import wraps

class RequestHandler(BaseHTTPRequestHandler):

    def get_mapping(self, path):
        """Maps a URL to a function."""
        url_parts = urlparse(path)
        if url_parts.path == '/hello/<username>':
            return self.hello
        return None

    def hello(self):
        """Returns a string with the text Hello followed by the value of the variable username."""
        username = self.request.form.get('username', 'World')
        return f'Hello, {username}'

    def do_GET(self):
        """Handles GET requests."""
        path = self.path
        func = self.get_mapping(path)
        if func:
            try:
                # Create a thread-safe environment for the function
                response = func(self)
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(response.encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(f'Error: {str(e)}'.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write('Page not found'.encode('utf-8'))

def register_mapping(url, func):
    """Registers a function to a URL."""
    def decorator(*args, **kwargs):
        def wrapper(self):
            return func(self, *args, **kwargs)
        return wrapper
    return decorator

class WebServer:
    def __init__(self):
        self.mapping = {}
        self.server = HTTPServer(('localhost', 8000), self)

    def start(self):
        self.server.start()

    def stop(self):
        self.server.stop()

    def register(self, url, func):
        self.mapping[url] = func

    def run(self):
        self.server.serve_forever()

# Create an instance of WebServer
web_server = WebServer()

# Register the function hello to the URL /hello/<username>
web_server.register('/hello/<username>', register_mapping('/hello/<username>')(RequestHandler().hello))

# Start the web server
web_server.start()

# Run the web server
def main():
    web_server.run()
    return web_server

if __name__ == "__main__":
    main()
