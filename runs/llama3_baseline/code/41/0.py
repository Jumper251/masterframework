from flask import Flask, request, redirect
from flask_sqlalchemy import SQLAlchemy
import uuid

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///url.db'
db = SQLAlchemy(app)

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.String(200), nullable=False)
    short_url = db.Column(db.String(6), nullable=False, unique=True)

    def __repr__(self):
        return f"URL('{self.original_url}', '{self.short_url}')"

@app.before_first_request
def create_tables():
    db.create_all()

def generate_short_code():
    return uuid.uuid4().hex[:6]

@app.route('/', methods=['POST'])
def shorten_url():
    original_url = request.json['original_url']
    short_url = generate_short_code()

    new_url = URL(original_url=original_url, short_url=short_url)
    db.session.add(new_url)
    db.session.commit()

    return { 'short_url': short_url }

@app.route('/<short_url>')
def redirect_url(short_url):
    url = URL.query.filter_by(short_url=short_url).first()
    if url:
        return redirect(url.original_url)
    else:
        return 'Invalid short URL', 404

if __name__ == '__main__':
    app.run(debug=True)