# Import required libraries
from flask import Flask, render_template_string, make_response
from flask_mail import Mail, Message
from jinja2 import Template
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Create a Flask app
app = Flask(__name__)

# Configure email settings
app.config['MAIL_SERVER'] ='smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email'
app.config['MAIL_PASSWORD'] = 'your_password'
app.config['MAIL_DEFAULT_SENDER'] = 'your_email'

# Initialize the mail extension
mail = Mail(app)

# Define a template for the email
email_template = '''
<!DOCTYPE html>
<html>
  <body>
    <h1>New Messages</h1>
    {% for message in messages %}
      <p>{{ message }}</p>
    {% endfor %}
  </body>
</html>
'''

# Define the endpoint
@app.route('/send_email', methods=['POST'])
def send_email():
    # Get the messages from the request
    messages = request.form.getlist('messages[]')

    # Render the email template
    template = Template(email_template)
    html = template.render(messages=messages)

    # Create a message
    msg = MIMEMultipart('alternative')
    msg.attach(MIMEText(html, 'html'))
    msg['Subject'] = 'New Messages'
    msg['From'] = app.config['MAIL_DEFAULT_SENDER']
    msg['To'] = request.form['recipient_email']

    # Send the email
    with smtplib.SMTP(app.config['MAIL_SERVER'], app.config['MAIL_PORT']) as smtp:
        smtp.starttls()
        smtp.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
        smtp.sendmail(app.config['MAIL_DEFAULT_SENDER'], msg['To'], msg.as_string())

    # Return a success response
    return make_response('Email sent successfully', 200)
