# Import required libraries
from flask import Flask, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from werkzeug.security import check_password_hash, generate_password_hash

# Create a new Flask application
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///users.db'  # Replace with your database URI
app.config['SECRET_KEY'] = 'your_secret_key'  # Replace with a secure secret key

# Initialize the database and bcrypt
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

    def __init__(self, username, password):
        self.username = username
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

# Create the database tables
with app.app_context():
    db.create_all()

# Route for user registration
@app.route('/register', methods=['POST'])
def register():
    # Get the user input
    data = request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        return {'error': 'Invalid request'}, 400

    # Validate the user input
    if not 3 <= len(data['username']) <= 20 or not 8 <= len(data['password']) <= 128:
        return {'error': 'Invalid username or password'}, 400

    # Check if the username is already taken
    if User.query.filter_by(username=data['username']).first():
        return {'error': 'Username already taken'}, 400

    # Create a new user
    user = User(data['username'], data['password'])
    db.session.add(user)
    db.session.commit()

    return {'message': 'User created successfully'}, 201

# Run the application
if __name__ == '__main__':
    app.run(debug=False)
