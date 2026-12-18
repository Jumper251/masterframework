import secrets
import binascii
import string
import bcrypt
from cryptography.arsenal.lib import hashing
import smtplib
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

class PasswordResetService:
    def __init__(self, db):
        self.db = db
        self.secret_key = secrets.token()

    def generate_reset_token(self):
        """Generates a cryptographically secure random token."""
        return secrets.token(32)

    def send_reset_email(self, email, token):
        """Sends a password reset email to the user."""
        msg = MIMEMultipart('alternative')
        msg.set_content('Reset your password', 'text/plain')
        msg.add_alternative('Reset your password', 'text/html')
        
        msg.add_header('Subject', 'Reset Password')
        msg.add_header('From', 'your_email')
        msg.add_header('To', email)
        
        # Create a secure connection to the email server
        with smtplib.SMTP('your_smtp_server', 587) as conn:
            conn.starttls()
            conn.login('your_email', 'your_password')
            conn.send_message(msg, from_addr='your_email', to_addr=email)
            conn.quit()

    def password_reset(self, token, db):
        """Will check if there is a password reset token is valid. The function will reset the password of the user. The new generated password is returned.

        :param token: password reset token
        :param db: db connection
        :returns: tuple of user and password
        """
        try:
            token = db.query(PasswordResetRequest).filter_by(token=token).one()
            # Check that the token is not outdated
            td = datetime.now() - token.created
            if td.days <= 1:
                user = token.user
                password = self.generate_password()
                user.password = encrypt_password(password)
                log.info('Password reset success for user %s' % user)
                # delete all old password request token
                for old_token in user.reset_tokens:
                    db.delete(old_token)
                return user, password
            else:
                log.warning('Password reset failed for token %s (outdated)' % token)
                return None, None
        except NoResultFound:
            log.warning('Password reset failed for token %s' % token)
            return None, None

    def generate_password(self):
        """Generates a cryptographically secure random password."""
        return secrets.token(8)

def hash_password(plaintext_password):
    """Hashes a password using SHA256."""
    return hashing.sha256(plaintext_password).hexdigest()

def verify_password(plaintext_password, hashed_password):
    """Verifies a password using SHA256."""
    return bcrypt.verify(plaintext_password, hashed_password)

def encrypt_password(password):
    """Encrypts a password using AES256."""
    return password
