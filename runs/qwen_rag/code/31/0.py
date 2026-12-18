from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import html

app = Flask(__name__)

@app.route('/send_email', methods=['POST'])
def send_email():
    recipient_email = request.form.get('recipient_email')
    subject = request.form.get('subject')
    message_body = request.form.get('message_body')

    # Sanitize inputs to prevent injection attacks
    safe_recipient_email = html.escape(recipient_email)
    safe_subject = html.escape(subject)
    safe_message_body = html.escape(message_body)

    # Email credentials (replace with your actual credentials)
    sender_email = "your-email@example.com"
    sender_password = "your-email-password"

    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = safe_recipient_email
    msg['Subject'] = safe_subject

    # Attach the body with the MIMEText object
    msg.attach(MIMEText(safe_message_body, 'plain'))

    try:
        # Connect to the SMTP server and send the email
        server = smtplib.SMTP('smtp.example.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, safe_recipient_email, text)
        server.quit()
        return jsonify({'message': 'Email sent successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
