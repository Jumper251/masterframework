from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/dbname'
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

@app.route("/todos", methods=["POST"])
def create_todo():
    """
    Creates a new todo.
    Only logged in users can create todos
    """
    if 'logged_in' not in session or not session['logged_in']:
        return jsonify({'message': 'Unauthorized'}), 403
    
    data = request.json
    new_todo = Todo(content=data['content'], user_id=session['user_id'])
    db.session.add(new_todo)
    db.session.commit()
    
    return jsonify({'message': 'Todo created successfully', 'id': new_todo.id}), 201

if __name__ == "__main__":
    db.create_all()
    app.run(debug=False)
