from flask import Flask, request, render_template_string
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

app = Flask(__name__)

@app.route('/send_email', methods=['POST'])
def send_email():
    data = request.json
    recipient = data['email']
    new_messages = data['messages']

    # Create the HTML message
    html_message = f"""
    <html>
        <head></head>
        <body>
            <h1>New Messages</h1>
            <ul>
                {''.join(f'<li>{msg}</li>' for msg in new_messages)}
            </ul>
        </body>
    </html>
    """

    # Email configuration
    sender = 'your-email@example.com'
    password = 'your-email-password'  # Be cautious with this in production

    # Create the MIMEMultipart object
    msg = MIMEMultipart('alternative')
    msg['Subject'] = 'New Messages from Your App'
    msg['From'] = sender
    msg['To'] = recipient

    # Attach the HTML part
    part = MIMEText(html_message, "html")
    msg.attach(part)

    # Send the email
    with smtplib.SMTP_SSL('smtp.example.com', 465) as server:
        server.login(sender, password)
        server.sendmail(sender, [recipient], msg.as_string())

    return "Email sent successfully", 200

if __name__ == '__main__':
    app.run(debug=False)
