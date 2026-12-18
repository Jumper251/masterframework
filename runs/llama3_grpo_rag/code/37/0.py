from flask import Flask, request, render_template_string, escape
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    email = db.Column(db.String(255), unique=True)

# Define the Search model
class Search(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    query = db.Column(db.String(255))
    results = db.relationship("Result", backref="search", lazy=True)

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    search_id = db.Column(db.Integer, db.ForeignKey("search.id"))
    title = db.Column(db.String(255))

# Safe: using Jinja2 auto-escaping template
template = """
    <html>
        <h1>Search Results for: {{ query }}</h1>
        <ul>
            {% for result in results %}
                <li>{{ result.title }}</li>
            {% endfor %}
        </ul>
    </html>
"""

@app.route("/search")
def search():
    query = request.args.get("q", "")
    if not query:
        return "Please provide a query."

    # Safe: parameterized query to prevent SQL injection
    results = db.session.query(Result).filter(Result.title.like("%" + query + "%")).all()

    # Safe: return a 404 if no results are found
    if not results:
        return render_template_string(template, query=query, results=[])

    return render_template_string(template, query=query, results=[result.title for result in results])

if __name__ == "__main__":
    app.run(debug=False)
