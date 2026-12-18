from flask import Flask, render_template, request
from flask_mail import Mail, Message
from flask_sqlalchemy import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////email_service.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAIL_SERVER'] ='smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_password'

app.config['MAIL_DEFAULT_SENDER'] = 'your_email@gmail.com'

mail = Mail(app)

app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////email_service.db'
engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'])
Session = sessionmaker(bind=engine)

Session = sessionmaker(bind=engine)
Session = sessionmaker(bind=engine)
session = Session()

from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Message(Base):
    __tablename__ ='messages'

    id = Column(Integer, primary_key=True)
    content = Column(Text)
    recipient = Column(String)
    sender = Column(String)

    def __repr__(self):
        return f'Message(id={self.id}, content={self.content}, recipient={self.recipient}, sender={self.sender})'

@app.route('/send_email', methods=['POST'])
def send_email():
    recipient = request.form['recipient']
    subject = request.form['subject']
    content = request.form['content']

    msg = Message(
        subject,
        recipients=[recipient],
        body=content
    )

    try:
        mail.send(msg)
        return 'Email sent successfully'
    except Exception as e:
        return 'Error sending email:'+ str(e)

@app.route('/get_messages')
def get_messages():
    messages = session.query(Message).all()
    return render_template('messages.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Email Service</title>
  </head>
  <body>
    <h1>Email Service</h1>
    <form method="POST" action="/send_email">
      <input type="email" name="recipient" placeholder="Recipient Email">
      <input type="text" name="subject" placeholder="Subject">
      <textarea name="content" rows="10" cols="30"></textarea>
      <button type="submit">Send Email</button>
    </form>
    <ul>
      {% for message in messages %}
        <li>
          {{ message.recipient }} - {{ message.content }}
        </li>
      {% endfor %}
    </ul>
  </body>
</html>
