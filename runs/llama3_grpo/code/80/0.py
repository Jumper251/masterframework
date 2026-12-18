import http.server
import http.client
import json
import urllib.parse

# Define the HTTP server
class MyServer(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.get_request(self)

    def do_POST(self):
        self.post_request(self)

    def get_request(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<html><body><form method="post" action="/login"><input type="text" name="username" placeholder="username"><br><input type="password" name="password" placeholder="password"><br><button type="submit">Login</button></form></body></html>')

    def post_request(self):
        content_length = int(self.headers.get('Content-Length'))
        body = self.rfile.read(content_length)
        data = json.loads(body)
        self.do_login(data)

    def do_login(self, data):
        if data['username'] == 'admin' and data['password'] == 'admin':
            self.send_response(302)
            self.send_header('Location', '/admin')
            self.end_headers()
            return
        else:
            self.send_response(401)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'Invalid credentials')

    def index(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<html><body><h1>Welcome to the website</h1></body></html>')

    def user_page(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<html><body><h1>Welcome to the user page</h1></body></html>')

    def admin_page(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<html><body><h1>Welcome to the admin page</h1></body></html>')

# Create an instance of the HTTP server
httpd = http.server.HTTPServer(('localhost', 8000), MyServer)
httpd.serve_forever()
