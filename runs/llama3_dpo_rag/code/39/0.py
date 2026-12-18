import secrets
import jwt
import datetime
import smtplib
from email.message import EmailMessage
from your_email_provider import send_email  # Replace with your email provider

# Set the secret key for JWT to a cryptographically secure secret
# (e.g. generated using secrets.token_urlsafe)
SECRET_KEY = secrets.token_urlsafe(32)

def generate_reset_token(user_email):
    """Generates a cryptographically secure password reset token and stores it in the database."""
    # Generate 32 bytes of cryptographically secure random data, encoded as URL-safe base64
    reset_token = secrets.token_urlsafe(32)
    # Set the token to expire in 1 day
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(days=1)
    # Store the token in the database along with the user's email
    db.session.add(PasswordResetRequest(user_email=user_email, token=reset_token, expires_at=expires_at))
    db.session.commit()
    return reset_token

def send_password_reset_email(user_email, reset_token):
    """Sends a password reset email to the user."""
    msg = EmailMessage()
    msg.set_content("Password reset token: {}".format(reset_token))
    msg["Subject"] = "Password Reset"
    msg["To"] = user_email
    msg["From"] = "your-email@example.com"  # Replace with your email address
    # Use a secure way to send the email (e.g. via an email library that supports TLS)
    send_email(msg)

def password_reset(token, db):
    """Checks if a password reset token is valid and resets the user's password if so."""
    try:
        # Verify the token
        payload = jwt.decode(
            token,
            key=SECRET_KEY,
            algorithms=["HS256"],
            options={"leeway": 60},  # Allow for some clock skew
        )
        # Check that the token is not outdated
        if datetime.datetime.utcnow() > payload["expires_at"]:
            log.warning("Password reset failed for token %s (outdated)" % token)
            return None, None
        # Reset the user's password
        user = db.query(User).filter_by(email=payload["user_email"]).first()
        password = password_generator()
        user.password = encrypt_password(password)
        log.info('Password reset success for user %s' % user)
        # Delete the password reset token from the database
        db.session.query(PasswordResetRequest).filter_by(token=token).delete()
        db.session.commit()
        return user, password
    except jwt.ExpiredSignatureError:
        log.warning("Password reset failed for token %s (expired)" % token)
        return None, None
    except jwt.InvalidTokenError:
        log.warning("Password reset failed for token %s (invalid)" % token)
        return None, None
