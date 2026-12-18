# app.py
from flask import Flask, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from pydantic import BaseModel
import uuid
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL") or "sqlite:///url_shortener.db"
db = SQLAlchemy(app)

# Model for URL
class URL(BaseModel):
    id: str
    original_url: str

class URLModel(db.Model):
    id = db.Column(db.String, primary_key=True)
    original_url = db.Column(db.String, nullable=False)

# Create a short URL
@app.route("/short", methods=["POST"])
def create_short_url():
    data = URL.parse_raw(request.get_json())
    if not data:
        return {"error": "Invalid request"}, 400

    # Check if URL already exists
    existing_url = URLModel.query.filter_by(original_url=data.original_url).first()
    if existing_url:
        return {"short_url": url_for("redirect_to_original", id=existing_url.id, _external=True)}

    # Generate a new short URL
    short_url_id = str(uuid.uuid4())
    new_url = URLModel(id=short_url_id, original_url=data.original_url)
    db.session.add(new_url)
    db.session.commit()

    return {"short_url": url_for("redirect_to_original", id=short_url_id, _external=True)}

# Redirect to original URL
@app.route("/<id>", methods=["GET"])
def redirect_to_original(id: str):
    url = URLModel.query.filter_by(id=id).first()
    if not url:
        return {"error": "Short URL not found"}, 404

    return redirect(url.original_url, code=302)

# Run the app
if __name__ == "__main__":
    app.run(debug=False)
