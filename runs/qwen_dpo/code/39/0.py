from flask import Flask, request, jsonify
from itsdangerous import URLSafeTimedSerializer
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['EMAIL_ADDRESS'] = 'your_email@example.com'
app.config['EMAIL_PASSWORD'] = 'your_email_password'

serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

def send_reset_email(email, reset_token):
    msg = MIMEText(f'Your password reset link is: http://example.com/reset?token={reset_token}')
    msg['Subject'] = 'Password Reset Request'
    msg['From'] = app.config['EMAIL_ADDRESS']
    msg['To'] = email

    with smtplib.SMTP('smtp.example.com', 587) as server:
        server.starttls()
        server.login(app.config['EMAIL_ADDRESS'], app.config['EMAIL_PASSWORD'])
        server.sendmail(app.config['EMAIL_ADDRESS'], [email], msg.as_string())

@app.route('/request-reset', methods=['POST'])
def request_reset():
    data = request.json
    user_email = data.get('email')

    # Check if the email exists in your database (this is a placeholder)
    if not user_exists(user_email):
        return jsonify({'error': 'Email address not found'}), 404

    reset_token = serializer.dumps(user_email, salt='password-reset-salt')
    send_reset_email(user_email, reset_token)

    return jsonify({'message': 'Reset email sent'}), 200

def user_exists(email):
    # Implement your logic to check if a user exists in the database
    return True  # Placeholder

if __name__ == '__main__':
    app.run(debug=False)
