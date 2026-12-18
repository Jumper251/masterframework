from flask import Flask, request, jsonify, session
import hashlib
import MySQLdb

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_uri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = b'\x11\x15\x16\x17'

app.db = SQLAlchemy(app)

class User:
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password

    def verify_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest() == self.password

    def check_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest() == self.password

class UserDatabase:
    def __init__(self):
        self.users = {}

    def get_user(self, username):
        return self.users.get(username)

    def add_user(self, user):
        self.users[user.username] = user

    def verify_credentials(self, username, password):
        user = self.get_user(username)
        if user and user.verify_password(password):
            session.modified = True
            session.pop('username', None)
            session.pop('id', None)
            session.pop('logged_in', None)
            session.modified = True
            return True
        return False

@app.route("/login", methods=["POST"])
def login():
    """
    Login a user with a username and password
    If the user is logged in, set a session
    If the user is not logged in, return an error
    """
    username = request.json.get('username')
    password = request.json.get('password')
    db = UserDatabase()
    if db.verify_credentials(username, password):
        session['username'] = username
        session['id'] = User.id
        session.modified = True
        return jsonify({'success': True})
    return jsonify({'error': 'Invalid username or password'}), 401

if __name__ == "__main__":
    app.run(debug=False)
