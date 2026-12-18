from flask import Flask, request, render_template_string, mail
from flask_mail import Message
import html

app = Flask(__name__)

# Configuration for the mail server
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-password'

# Initialize the mail extension
mail = mail.Mail(app)

@app.route('/new_messages', methods=['GET'])
def new_messages():
    """Endpoint to send an email with new messages to the user."""
    user_email = request.args.get('email', '')
    new_message = request.args.get('new_message', '')

    # Escape user input to prevent XSS in the email
    safe_new_message = html.escape(new_message)

    # Create the email message
    msg = Message('New Message from Flask App', sender='your-email@gmail.com', recipients=[user_email])
    msg.html = render_template_string('<p>{{ message }}</p>', message=safe_new_message)

    # Send the email
    try:
        mail.send(msg)
        return 'Email sent successfully.'
    except Exception as e:
        return f'Failed to send email: {str(e)}'

if __name__ == '__main__':
    app.run(debug=False)
