from flask import Flask, request, render_template_string, escape
from flask_sqlalchemy import SQLAlchemy
import mysql.connector

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://user:password@localhost/db_name"
db = SQLAlchemy(app)

class Pagina(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(80), nullable=False)

@app.route('/search', methods=["GET"])
def search_pages():
    query = request.args.get('q', '')
    query = escape(query)  # Escape special characters
    paginas = Pagina.query.filter(Pagina.title.like(f'%{query}%')).all()
    return render_template_string('''
        <html>
            <h1>Search Results for: {{ query }}</h1>
            <ul>
            {% for pagina in paginas %}
                <li>{{ pagina.title }}</li>
            {% endfor %}
            </ul>
        </html>
    ''', query=query)

if __name__ == "__main__":
    app.run(debug=True)
