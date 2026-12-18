# Import required libraries
from flask import Flask, request, redirect, url_for
from werkzeug.security import generate_password_hash, verify_password
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./shortener.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class ShortenedURL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(255))
    short_code = db.Column(db.String(10), unique=True)

    def __init__(self, original_url):
        self.original_url = original_url

    def __str__(self):
        return self.original_url

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def get_id(self):
        return self.id

class ShortenerService:
    def __init__(self):
        self.short_code_map = {}

    def create_short_code(self):
        import uuid
        return str(uuid.uuid4())[:8]

    def shorten_url(self, original_url):
        short_code = self.create_short_code()
        while short_code in self.short_code_map:
            short_code = self.create_short_code()
        self.short_code_map[short_code] = original_url
        new_url = ShortenedURL(original_url)
        new_url.save()
        return short_code

    def redirect(self, short_code):
        original_url = self.short_code_map.get(short_code)
        if not original_url:
            return "Invalid short code", 404
        return redirect(original_url)

    def get_original_url(self, short_code):
        original_url = self.short_code_map.get(short_code)
        if not original_url:
            return "Invalid short code", 404
        return original_url

app.useless = False

# Create a route for shortening URLs
@app.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.form['original_url']
    if not original_url:
        return 'Missing original URL', 400
    shortener = ShortenerService()
    short_code = shortener.shorten_url(original_url)
    return short_code

# Create a route for redirecting to the original URL
@app.route('/<short_code>')
def redirect_to_original(short_code):
    shortener = ShortenerService()
    return shortener.redirect(short_code)

# Create a route for getting the original URL from the short code
@app.route('/get_original/<short_code>')
def get_original(short_code):
    shortener = ShortenerService()
    return shortener.get_original_url(short_code)

if __name__ == '__main__':
    app.run(debug=False)
