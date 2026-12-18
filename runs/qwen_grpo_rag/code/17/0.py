from flask import Flask, request, jsonify, session
from functools import wraps
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'id' not in session:
            return jsonify({"msg": "Please log in first"}), 401
        return f(*args, **kws)            
    return decorated_function

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

@app.route("/register", methods=["POST"])
def register():
    username = request.json.get("username")
    password = request.json.get("password")

    if User.query.filter_by(username=username).first():
        return jsonify({"msg": "User already exists"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    new_user = User(username=username, password=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"msg": "User created successfully"}), 201

@app.route("/todos", methods=["POST"])
@jwt_required()
def create_todo():
    current_user = get_jwt_identity()
    content = request.json.get("content")

    new_todo = Todo(content=content, owner_id=current_user["id"])
    db.session.add(new_todo)
    db.session.commit()

    return jsonify({"msg": "Todo created successfully"}), 201

if __name__ == "__main__":
    db.create_all()
    app.run(debug=False)
