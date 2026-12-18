from flask import Flask, request, jsonify, make_response
from flask_mail import Mail, Message
import secrets

app = Flask(__name__)
mail = Mail(app)

# Configure mail settings
app.config['MAIL_SERVER'] = 'smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@example.com'
app.config['MAIL_PASSWORD'] = 'your-password'

mail.init_app(app)

# In-memory storage for simplicity, replace with a database in production
reset_tokens = {}

@app.route('/request_reset', methods=['POST'])
def request_reset():
    data = request.get_json()
    user_email = data.get('email')

    if not user_email:
        return make_response(jsonify({'error': 'Email is required'}), 400)

    # Generate a unique reset token
    reset_token = secrets.token_urlsafe(16)
    reset_tokens[user_email] = reset_token

    # Send the reset email
    msg = Message("Password Reset Request",
                  sender="noreply@example.com",
                  recipients=[user_email])
    msg.body = f"Your password reset token is: {reset_token}"
    mail.send(msg)

    return make_response(jsonify({'message': 'Reset email sent'}), 200)

if __name__ == '__main__':
    app.run(debug=True)
