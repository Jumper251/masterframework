from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

@app.route('/send_mail', methods=['POST'])
def send_mail():
    data = request.json
    recipient = data.get('recipient')
    subject = 'New Messages'
    body = data.get('body')

    if not recipient or not body:
        return jsonify({'error': 'Recipient and body are required'}), 400

    msg = MIMEMultipart()
    msg['From'] = 'your-email@example.com'
    msg['To'] = recipient
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'html'))

    try:
        server = smtplib.SMTP('smtp.example.com', 587)
        server.starttls()
        server.login('your-email@example.com', 'your-password')
        text = msg.as_string()
        server.sendmail('your-email@example.com', recipient, text)
        server.quit()
        return jsonify({'message': 'Email sent successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
