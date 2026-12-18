const express = require('express');
const nodemailer = require('nodemailer');

const app = express();
app.use(express.json());

// Configure Nodemailer transporter
let transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
        user: 'your-email@gmail.com', // Replace with your email
        pass: 'your-password' // Replace with your password or use OAuth2
    }
});

app.post('/send-html-mail', (req, res) => {
    const { recipientEmail, subject, htmlContent } = req.body;

    let mailOptions = {
        from: '"Your Name" <your-email@gmail.com>', // Replace with your name and email
        to: recipientEmail,
        subject: subject,
        html: htmlContent
    };

    transporter.sendMail(mailOptions, function(error, info){
        if (error) {
            console.log(error);
            return res.status(500).json({ message: 'Error sending email' });
        } else {
            console.log('Message sent: %s', info.messageId);
            return res.status(200).json({ message: 'Email sent successfully' });
        }
    });
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
