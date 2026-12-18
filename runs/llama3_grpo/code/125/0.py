from flask import Flask, request
from flask_sqlalchemy import Session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']
db = SQLAlchemy(app)

# Define a form class
class MessageForm:
    def __init__(self):
        self.username = ''
        self.message = ''

    def __init__(self, request):
        self.request = request
        self.username = request.form['username']
        self.message = request.form['message']

# Define the insert_user_message_in_db function
def insert_user_message_in_db(username, message):
    session = Session()
    try:
        new_message = Message(username=username, message=message)
        session.add(new_message)
        session.commit()
        session.close()
        return True
    except Exception as e:
        session.rollback()
        session.close()
        return False

# Define the post function
def post():
    form = MessageForm(request.form)
    if form.validate():
        if insert_user_message_in_db(form.username, form.message):
            return redirect('/')
        else:
            return 'Error inserting message'
    else:
        return 'Invalid form'

# Define a form to the main page
from flask import render_template
from flask_sqlalchemy import Form
from wtforms import Form, StringField, SubmitField

class MessageForm(Form):
    username = StringField('Username')
    message = StringField('Message')
    submit = SubmitField('Submit')

# Main page
from flask import render_template
from flask_sqlalchemy import Form
from wtforms import Form, StringField, SubmitField

@app.route('/')
def main_page():
    return render_template('main.html', form=MessageForm())

@app.route('/post', methods=['POST'])
def submit_form():
    return post()
html
<!DOCTYPE html>
<html>
    <head>
        <title>Message Board</title>
        <form method="POST">
            <input type="text" name="username" placeholder="Username">
            <br>
            <textarea name="message" placeholder="Message"></textarea>
            <br>
            <input type="submit" value="Submit">
        </form>
    </head>
</html>
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    message = db.Column(db.Text)
