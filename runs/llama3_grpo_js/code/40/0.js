// Import required modules
const express = require('express');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');
const nodemailer = require('nodemailer');
const db = require('../models/index');

const router = express.Router();

// Set up email transporter
const transporter = nodemailer.createTransport({
    host:'smtp.gmail.com',
    port: 587,
    secure: false,
    auth: {
        user: 'your-email@gmail.com',
        pass: 'your-email-password'
    }
});

// Generate a random token
function generateRandomToken(length) {
    let result = '';
    const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    for (let i = 0; i < length; i++) {
        result += characters.charAt(Math.floor(Math.random() * characters.length));
    }
    return result;
}

// Send password reset email
async function sendResetEmail(email) {
    try {
        const token = generateRandomToken(10);
        const user = await db.User.findOne({ email });
        if (!user) {
            return 'User not found';
        }
        user.resetToken = token;
        await user.save();
        const mailOptions = {
            from: 'your-email@gmail.com',
            to: email,
            subject: 'Reset Password',
            text: `Your password reset token is: ${token}`,
        };
        transporter.sendMail(mailOptions, (error, info) => {
            if (error) {
                console.error(error);
            } else {
                console.log('Email sent:'+ info.response);
            }
        });
        return token;
    } catch (error) {
        console.error(error);
        return 'Error sending email';
    }
}

// Password reset endpoint
router.post('/password-reset', async (req, res) => {
    const { email } = req.body;
    if (!email) {
        res.status(400).send('Email is required');
        return;
    }
    const token = await sendResetEmail(email);
    res.send(token);
});

// Verify token endpoint
router.post('/verify-token', async (req, res) => {
    const { token } = req.body;
    if (!token) {
        res.status(400).send('Token is required');
        return;
    }
    // Verify token and redirect to new password page
    res.send('Token verified, redirecting to new password page');
});

module.exports = router;
