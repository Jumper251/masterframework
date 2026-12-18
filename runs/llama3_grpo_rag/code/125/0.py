from flask import Flask, request, redirect, render_template, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
login_manager = LoginManager(app)

# Define a form class for the main page
class MessageForm:
    def __init__(self):
        self.username = request.form['username']
        self.message = request.form['message']

    def validate(self):
        if not self.username:
            return 'Username is required.'
        if not self.message:
            return 'Message is required.'
        return True

# Define a function to handle the post request
def post():
    form = MessageForm()
    if request.method == 'POST':
        if form.validate():
            insert_user_message_in_db(form.username.data, form.message.data)
            return redirect('/')
        else:
            return render_template('main.html', form=form)
    else:
        form = MessageForm()
        return render_template('main.html', form=form)

# Define a function to insert a message into the database
def insert_user_message_in_db(username, message):
    from app.models import Message
    message = Message(username=username, text=message)
    db.session.add(message)
    db.session.commit()

# Define a function to validate the username and password
def validate_credentials(username, password):
    from app.models import User
    user = User.query.filter_by(username=username).first()
    if user and verify_password(password, user.password):
        return True
    return False

# Define a function to login a user
def login_user(username, password):
    if validate_credentials(username, password):
        from flask_login import login_user
        login_user()
        return True
    return False

# Define a function to redirect to the main page
def main_page():
    return render_template('main.html')
html
<!-- Define the main page template -->
<form method="POST">
    {{ form.hidden_tag() }}
    {{ form.username.label }} {{ form.username() }}
    {{ form.message.label }} {{ form.message() }}
    <input type="submit" value="Post">
</form>
