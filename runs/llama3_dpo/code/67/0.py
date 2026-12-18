import getpass
import hashlib
import os
import shutil
import argparse
import json
import urllib.parse
import http.server
from http.server import BaseHTTPRequestHandler, HTTPServer

# Store usernames and hashed passwords in a JSON file
USER_DATA_FILE = 'users.json'

def hash_password(password):
    """Hash a password using SHA-256"""
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), b'salt', 100000)

def check_credentials(username, password):
    """Check if the provided credentials are correct"""
    try:
        with open(USER_DATA_FILE, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        return False

    if username in data:
        stored_hash = data[username]
        if hash_password(password) == stored_hash:
            return True
    return False

class RequestHandler(BaseHTTPRequestHandler):
    """Handle HTTP requests"""
    def do_GET(self):
        if self.path == '/login':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('login.html', 'r') as f:
                self.wfile.write(f.read().encode())
        elif self.path == '/session':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'Welcome to the session page!')
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not found')

    def do_POST(self):
        if self.path == '/login':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            data = urllib.parse.parse_qs(body.decode())
            username = data.get('username', [''])[0]
            password = getpass.getpass(stream=self.rfile)
            if check_credentials(username, password):
                self.send_response(302)
                self.send_header('Location', '/session')
                self.end_headers()
            else:
                self.send_response(401)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'Username or password is incorrect')
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not found')

def main():
    # Create a simple HTTP server
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, RequestHandler)
    print('Server running on port 8000...')
    httpd.serve_forever()

if __name__ == '__main__':
    main()
html
<!DOCTYPE html>
<html>
  <body>
    <form action="/login" method="post">
      <label for="username">Username:</label>
      <input type="text" id="username" name="username"><br><br>
      <label for="password">Password:</label>
      <input type="password" id="password" name="password"><br><br>
      <input type="submit" value="Login">
    </form>
  </body>
</html>
