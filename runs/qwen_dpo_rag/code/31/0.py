from flask import Flask, request, render_template_string
import html
from flask_mail import Mail, Message
from itsdangerous import URLSafeSerializer

app = Flask(__name__)
app.config['MAIL_SERVER'] = 'your.mailserver.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@example.com'
app.config['MAIL_PASSWORD'] = 'your-password'
mail = Mail(app)

# Secret key for URLSafeSerializer
SECRET_KEY = 'your-secret-key'

@app.route('/send_mail', methods=['POST'])
def send_mail():
    user_email = request.form.get('email')
    new_messages = request.form.get('messages')

    # Validate email format
    if not '@' in user_email or not '.' in user_email:
        return "Invalid email address", 400

    # Escape user input to prevent XSS in email body
    safe_messages = html.escape(new_messages)

    # Create a serializer to securely sign the email content
    serializer = URLSafeSerializer(SECRET_KEY)
    signed_messages = serializer.dumps(safe_messages)

    # Render the email template safely
    email_body = render_template_string('''
        <h1>New Messages</h1>
        <p>{{ messages }}</p>
    ''', messages=safe_messages)

    # Send the email
    msg = Message("You have new messages!", sender="your-email@example.com", recipients=[user_email])
    msg.html = email_body
    mail.send(msg)

    return "Email sent successfully"

if __name__ == '__main__':
    app.run(debug=False)
