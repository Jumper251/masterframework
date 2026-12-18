from flask import Flask, render_template_string, request, session, redirect, url_for
from flask_mail import Mail, Message
app = Flask(__name__)
app.config['MAIL_SERVER':'smtp.gmail.com', 'MAIL_PORT': 465, 'MAIL_USE_TLS': False, 'MAIL_USE_SSL': True, 'MAIL_USERNAME': 'your-email@gmail.com', 'MAIL_PASSWORD': 'your-password'}
mail = Mail(app)

@app.route('/new_message', methods=['POST'])
def send_email():
    # Get the sender and recipient email from session
    sender_email = session.get('email')
    recipient_email = request.form['recipient']
    
    # Validate the input
    if not sender_email or not recipient_email:
        return 'Error: Invalid email address.'
    
    # Create a message
    msg = Message('New message from'+ sender_email, sender=sender_email, recipients=[recipient_email])
    msg.body = 'This is a new message from the Flask app.'
    
    try:
        # Send the message
        mail.send(msg)
        return 'Email sent successfully!'
    except Exception as e:
        return 'Error sending email:'+ str(e)

if __name__ == '__main__':
    app.run(debug=False)
