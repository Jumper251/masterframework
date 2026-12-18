// Import required libraries
const bcrypt = require('bcrypt');
const mongoose = require('mongoose');
const express = require('express');
const router = express.Router();

// Import User model
const User = require('./models/user');

// Connect to MongoDB database
mongoose.connect('mongodb://localhost:27017/mydatabase', { useNewUrlParser: true, useUnifiedTopology: true });

// Create a new user
router.post('/register', (req, res) => {
    const { username, password, firstName, lastName, email } = req.body;
    
    // Check if username already exists
    User.findOne({ username: username }, (err, user) => {
        if (err) {
            console.error(err);
            res.status(500).send({ message: 'Error finding user' });
            return;
        }
        
        if (user) {
            res.status(400).send({ message: 'Username already exists' });
            return;
        }
        
        // Hash the password
        bcrypt.hash(password, 10, (err, hash) => {
            if (err) {
                console.error(err);
                res.status(500).send({ message: 'Error hashing password' });
                return;
            }
            
            // Create a new user
            const user = new User({
                username,
                password: hash,
                firstName,
                lastName,
                email
            });
            
            user.save((err) => {
                if (err) {
                    console.error(err);
                    res.status(500).send({ message: 'Error saving user' });
                    return;
                }
                
                res.send({ message: 'Registration successful' });
            });
        });
    });
});

// Close the database connection
process.on('SIGINT', () => {
    mongoose.disconnect();
});
// User model
const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
    username: {
        type: String,
        unique: true,
        required: true
    },
    password: {
        type: String,
        required: true
    },
    firstName: {
        type: String,
        required: true
    },
    lastName: {
        type: String,
        required: true
    },
    email: {
        type: String,
        unique: true,
        required: true
    }
});

module.exports = mongoose.model('User', userSchema);
