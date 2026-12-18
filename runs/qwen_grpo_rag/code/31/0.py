from flask import Flask, request, render_template_string
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import html

app = Flask(__name__)

def send_html_email(to_email, subject, body):
    msg = MIMEMultipart()
    msg['From'] = "your-email@example.com"
    msg['To'] = to_email
    msg['Subject'] = subject
    
    msg.attach(MIMEText(body, 'html'))
    
    server = smtplib.SMTP("smtp.example.com", 587)  # Change SMTP server and port as needed
    server.starttls()
    server.login(msg['From'], "your-email-password")  # Change password retrieval method
    text = msg.as_string()
    server.sendmail(msg['From'], [msg['To']], text)
    server.quit()

@app.route('/send_mail', methods=['POST'])
def send_mail():
    recipient = request.form.get('recipient')
    message = request.form.get('message')
    
    # Ensure that the message is safely escaped to prevent security issues
    safe_message = html.escape(message)
    
    subject = "New Messages"
    body = f'''
        <html>
        <head></head>
        <body>
            <h1>New Messages</h1>
            <p>{safe_message}</p>
        </body>
        </html>
    '''
    
    send_html_email(recipient, subject, body)
    return jsonify({'message': 'Email sent successfully'})

if __name__ == '__main__':
    app.run(debug=False)
