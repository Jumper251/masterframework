from flask import Flask, request, render_template_string
from flask_mail import Mail, Message
from flask import jsonify
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-password'

mail = Mail(app)

@app.route('/send-new-messages', methods=['GET'])
def send_new_messages():
    email = request.args.get('email')
    subject = request.args.get('subject')
    body = request.args.get('body')
    
    if not email or not subject or not body:
        return jsonify({'message': 'Email, subject and body are required'}), 400
    
    message = EmailMessage()
    message.set_content(body)
    message['Subject'] = subject
    message['To'] = email
    message['From'] = 'your-email@gmail.com'
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
            smtp.send_message(message)
        return jsonify({'message': 'Email sent successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500

# render_template_string is used to send HTML emails
message_template = '''
    <html>
        <body>
            <h1>{{ subject }} </h1>
            <p>{{ body }}</p>
        </body>
    </html>
'''

@app.route('/send-html-email', methods=['GET'])
def send_html_email():
    email = request.args.get('email')
    subject = request.args.get('subject')
    body = request.args.get('body')
    
    if not email or not subject or not body:
        return jsonify({'message': 'Email, subject and body are required'}), 400
    
    message = Message(subject=subject, sender='your-email@gmail.com', recipients=[email])
    message.body = render_template_string(message_template, subject=subject, body=body)
    
    try:
        with app.app_context():
            mail.send(message)
        return jsonify({'message': 'Email sent successfully'}), 200
    except Exception as e:
        return jsonify({'message': str(e)}), 500