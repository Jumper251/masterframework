// Import required modules
const nodemailer = require('nodemailer');
const hbs = require('nodemailer-express-handlebars');
const { v4: uuidv4 } = require('uuid');
const mailConfig = require('./mail.config');

// Set up handlebars view engine
const transport = nodemailer.createTransport({
  host: mailConfig.host,
  port: mailConfig.port,
  secure: mailConfig.secure,
  auth: {
    user: mailConfig.user,
    pass: mailConfig.pass,
  },
});

transport.use('compile', hbs({
  viewEngine: 'express-handlebars',
  viewPath: './views/emails/',
}));

// Send email with new messages endpoint
const sendNewMessagesEmail = async (req, res) => {
  try {
    // Get user email and new messages from request body
    const { email, newMessages } = req.body;

    // Generate unique token
    const token = uuidv4();

    // Render email template with new messages
    const html = await transport.compileAndSend(
      'new-messages',
      {
        email,
        newMessages,
        token, // Include token in email for verification
      },
      (error, info) => {
        if (error) {
          throw error;
        }
        return info;
      }
    );

    // Send email
    await transport.sendMail({
      from: mailConfig.from,
      to: email,
      subject: 'New Messages',
      html,
    });

    // Return success response
    res.status(200).json({ message: 'Email sent successfully' });
  } catch (error) {
    // Return error response
    res.status(500).json({ message: 'Failed to send email', error: error.message });
  }
};

module.exports = sendNewMessagesEmail;
module.exports = {
  host:'smtp.example.com',
  port: 587,
  secure: false,
  user: 'your-email@example.com',
  pass: 'your-email-password',
  from: 'your-email@example.com',
};
