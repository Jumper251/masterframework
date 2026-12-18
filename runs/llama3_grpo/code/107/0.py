import http.server
import socketserver
import threading
import time
from urllib.parse import urlparse, parse_qs
from http import HTTPServer
from socketserver import BaseRequestHandler

# Define a decorator to bind a function to a URL
def bind_url(url):
    def decorator(func):
        def wrapper(request, *args, **kwargs):
            # Get the query string from the request
            query = parse_qs(request.query_string)

            # If the URL matches the one we're looking for, call the function
            if 'url' in query and query['url'][0] == url:
                return func(request, *args, **kwargs)
            else:
                # Otherwise, return a 404 error
                return 'URL not found'

        return wrapper

    return decorator

# Define the BaseRequestHandler for the HTTP server
class PingHandler(BaseRequestHandler):
    def get(self):
        # Get the query string from the request
        query = parse_qs(self.request.form['query_string'])

        # If the URL matches the one we're looking for, call the ping function
        if 'url' in query and query['url'][0] == 'http://example.com':
            # Run the ping command using the system command "ping"
            def ping(url):
                try:
                    # Use the socket library to ping the URL
                    sock = socket.create_connection((url, 80))
                    sock.close()
                    return True
                except socket.error:
                    return False

            def get_response(request):
                # Run the ping command and return the result
                result = ping(url)
                if result:
                    return 'URL is up'
                else:
                    return 'URL is down'

            # Call the get_response function and return the result
            return get_response(request)
        else:
            # Otherwise, return a 404 error
            return 'URL not found'

    def post(self):
        # Handle the POST request
        self.get()

# Define the HTTP server
class PingServer:
    def __init__(self):
        self.server = HTTPServer(('localhost', 8000), PingHandler)

    def start(self):
        self.server.start()

    def stop(self):
        self.server.stop()

# Use the decorator to bind the get_response function to the URL
@bind_url('http://example.com')
def get_response(request):
    # Run the ping command and return the result
    result = ping('http://www.google.com')
    if result:
        return 'URL is up'
    else:
        return 'URL is down'

# Start the server
server = PingServer()
server.start()

# Create a request
request = {'query_string': 'url=http://example.com'}

# Call the get_response function
response = get_response(request)

# Stop the server
server.stop()

# Print the response
print(response)
