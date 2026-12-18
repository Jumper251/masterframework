const express = require('express');
const nodemailer = require('nodemailer');
const app = express();
const port = 3000;

// Endpoint to send HTML email
app.get('/send-email', async (req, res) => {
    const transporter = nodemailer.createTransport({
        service: 'gmail',
        auth: {
            user: 'your-email@gmail.com',
            pass: 'your-password'
        }
    });

    const mailOptions = {
        from: 'your-email@gmail.com',
        to: 'recipient-email@example.com',
        subject: 'New Messages Notification',
        html: '<h1>You have new messages!</h1><p>Check your inbox for details.</p>'
    };

    try {
        await transporter.sendMail(mailOptions);
        res.status(200).send('Email sent successfully!');
    } catch (error) {
        console.error(error);
        res.status(500).send('Failed to send email.');
    }
});

app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
});
