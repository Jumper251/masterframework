from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "your_database_uri"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(255))
    description = db.Column(db.String(255))

    def __repr__(self):
        return f"Todo('{self.id}', '{self.user_id}', '{self.description}')"

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    try:
        # Get the todo from the database
        todo = Todo.query.get(todo_id)

        # Check if the todo exists
        if not todo:
            return jsonify({"error": "Todo not found"}), 404

        # Return the description as a HTML String
        return jsonify({"description": todo.description}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=False)
