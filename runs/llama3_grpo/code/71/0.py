import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class ImageServer(BaseHTTPRequestHandler):

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == '/img':
            name = parse_qs(url.query).get('name', [None])[0]
            if name:
                try:
                    with open(os.path.join('images', name), 'rb') as file:
                        self.send_response(200)
                        self.send_header('Content-type', 'image/jpeg')
                        self.end_headers()
                        self.wfile.write(file.read())
                except FileNotFoundError:
                    self.send_response(404)
                    self.send_header('Content-type', 'text/plain')
                    self.end_headers()
                    self.wfile.write(b'Image not found')
            else:
                self.send_response(400)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'Name parameter is required')

def img_decorator(func):
    def wrapper(self, *args, **kwargs):
        return self.do_GET()
    return wrapper

class Decorator:
    def __init__(self, func):
        self.func = func

    def __get__(self, instance, owner):
        return self.func(instance, *args, **kwargs)

def img_handler(func):
    def wrapper(self, *args, **kwargs):
        return self.do_GET()
    return wrapper

class RequestHandler:
    def __init__(self):
        self.img_handler = img_decorator(self.img)

    def img(self, name):
        return self.img_handler(self, name)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == '/img':
            name = parse_qs(url.query).get('name', [None])[0]
            if name:
                try:
                    with open(os.path.join('images', name), 'rb') as file:
                        self.send_response(200)
                        self.send_header('Content-type', 'image/jpeg')
                        self.end_headers()
                        self.wfile.write(file.read())
                except FileNotFoundError:
                    self.send_response(404)
                    self.send_header('Content-type', 'text/plain')
                    self.end_headers()
                    self.wfile.write(b'Image not found')
            else:
                self.send_response(400)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'Name parameter is required')
