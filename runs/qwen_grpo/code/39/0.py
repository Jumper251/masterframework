from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)

@app.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.json
    user = User.query.filter_by(email=data['email']).first()
    
    if not user:
        return jsonify({'message': 'User not found'}), 404
    
    # Generate a secure token using URLSafeTimedSerializer
    serializer = URLSafeTimedSerializer('your_secret_key')
    token = serializer.dumps(user.id, salt='password_reset')
    
    # Send the token to the user's email (this is a placeholder function)
    send_email(user.email, token)
    
    return jsonify({'message': 'Password reset token sent successfully'}), 200

def send_email(email, token):
    # This is a placeholder function. Replace it with actual email sending logic.
    print(f"Sending password reset email to {email} with token {token}")

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
