from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_connection_string"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    completed = db.Column(db.Boolean)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    todos = db.relationship("Todo", backref="user", lazy=True)

@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    try:
        user = User.query.get(username)
        if user is None:
            return jsonify({"error": "User not found"}), 404

        todos = user.todos.all()
        return jsonify([todo.to_dict() for todo in todos])
    except Exception as e:
        return jsonify({"error": "An error occurred"}), 500

def to_dict(self):
    return {
        "id": self.id,
        "title": self.title,
        "completed": self.completed,
    }
