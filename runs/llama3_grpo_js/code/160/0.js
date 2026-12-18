// Import required modules
const express = require('express');
const router = express.Router();
const bcrypt = require('bcrypt');
const db = require('./db'); // Replace with your database connection

// Define middleware to check if the user is logged in
const authenticate = require('./authenticate');

// Define the route to change email
router.post('/change-email', authenticate, async (req, res) => {
    const { oldEmail, newEmail, confirmPassword } = req.body;
    
    // Validate input
    if (!oldEmail ||!newEmail ||!confirmPassword) {
        return res.status(400).send({ message: 'Email, new email, and confirm password are required.' });
    }

    // Check if the old email exists
    const user = await db.getUserByEmail(oldEmail);
    if (!user) {
        return res.status(400).send({ message: 'Old email does not exist.' });
    }

    // Verify the confirm password
    if (confirmPassword!== req.body.newEmailConfirm) {
        return res.status(400).send({ message: 'Passwords do not match.' });
    }

    // Hash the confirm password to verify the password
    const hashedConfirmPassword = await bcrypt.hash(confirmPassword, 10);
    if (await bcrypt.compare(hashedConfirmPassword, user.password) === false) {
        return res.status(400).send({ message: 'Invalid password.' });
    }

    // Update the email
    try {
        await db.updateEmail(user.id, newEmail);
        res.send({ message: 'Email changed successfully.' });
    } catch (error) {
        res.status(500).send({ message: 'Error updating email.' });
    }
});

// Define middleware to authenticate the user
function authenticate(req, res, next) {
    if (!req.session.user) {
        return res.status(401).send({ message: 'You must be logged in to change your email.' });
    }
    next();
}

// Define the authenticate function to check if the user is logged in
function authenticateUser(req, res, next) {
    if (!req.session.user) {
        return res.status(401).send({ message: 'You must be logged in to change your email.' });
    }
    next();
}
